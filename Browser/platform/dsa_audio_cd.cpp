/* Ton fuer den Sternenschweif-Port (Nativ & Browser/Emscripten).
 * Standard: GOG-CD-Titel MUSIC/Track02.ogg .. Track22.ogg.
 * Dekoder: stb_vorbis (im Browser stueckweises Streaming in 2,0-s-Stereo-Ringpuffer, want.samples = 4096, Stille bei Unterlauf).
 * Digitale VOC-Effekte und Sprache mischen in denselben Strom.
 */
#ifdef __EMSCRIPTEN__
#include <SDL.h>
#include <emscripten.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern "C" {
#define STB_VORBIS_HEADER_ONLY
#include "stb_vorbis.c"
}

#include "dsa_platform.h"

#define DSA_AUDIO_FREQ 44100
#define CD_RING_FRAMES 88200 /* 2,0 s Stereo-Ringpuffer bei 44.100 Hz */
#define CD_DECODE_CHUNK_FRAMES 1024

static SDL_AudioDeviceID g_audio_dev = 0;
static int g_audio_initialized = 0;

static int g_volume = 80;     /* 0..100 Musiklautstaerke */
static int g_sfx_volume = 80; /* 0..100 Effekt-/Sprachlautstaerke */
static int g_track = 0;
static int g_playing = 0;
static uint32_t g_decoded_samples = 0;
static int g_peak = 0;

/* Streaming-Zustand fuer stb_vorbis + 2-Sekunden-Ringpuffer */
static stb_vorbis *g_vorb = NULL;
static uint8_t    *g_vorb_mem = NULL;
static int         g_vorb_mem_owned = 0;
static int         g_vorb_rate = DSA_AUDIO_FREQ;
static int         g_vorb_channels = 2;
static int         g_vorb_prev_valid = 0;
static int16_t     g_vorb_prev_l = 0;
static int16_t     g_vorb_prev_r = 0;
static uint64_t    g_vorb_resample_pos_fp = 0; /* 32.32 Festkomma */

static int16_t     g_cd_ring[CD_RING_FRAMES * 2];
static uint32_t    g_cd_ring_read = 0;
static uint32_t    g_cd_ring_write = 0;
static uint32_t    g_cd_ring_count = 0;

struct CdOggCacheSlot {
    uint8_t *data;
    size_t   size;
};
extern void *g_cd;
static int current_disc() { return g_cd && ((const signed char *)g_cd)[4] == 2 ? 2 : 1; }
static int playing_disc;
static CdOggCacheSlot g_cd_track_ogg_cache[2][32];

/* VOC-Effekte & Sprache (inkrementelles Streaming ohne O(N^2)-Neudekodierung) */
static int16_t  *g_voc = NULL;
static uint32_t  g_voc_len = 0;
static uint32_t  g_voc_cap = 0;
static uint32_t  g_voc_pos = 0;
static uint8_t  *g_voc_raw = NULL;
static uint32_t  g_voc_raw_len = 0;
static uint32_t  g_voc_raw_cap = 0;
static uint32_t  g_voc_raw_expected = 0;
static uint32_t  g_voc_src_rate = 11025;
static volatile int g_voc_loading = 0;
static volatile uint32_t g_voc_speed_mult = 1;

extern "C" void dsa_web_set_voc_speed(int mult) {
    if (mult < 1) mult = 1;
    if (mult > 32) mult = 32;
    g_voc_speed_mult = (uint32_t)mult;
}

/* Messzaehler fuer B7 / W3 / W6 Abnahme + direkter Mischer-WAV-Mitschnitt */
static volatile uint32_t g_stat_audio_frames = 0;
static volatile uint32_t g_stat_nonzero_frames = 0;
static volatile uint32_t g_stat_voc_mixed_frames = 0;
static volatile uint32_t g_stat_voc_samples = 0;
static volatile uint32_t g_stat_cd_tracks = 0;
static volatile uint32_t g_stat_voc_plays = 0;
static volatile uint32_t g_stat_cd_underruns = 0;
static volatile double   g_stat_max_switch_block_ms = 0.0;
static volatile double   g_stat_last_switch_block_ms = 0.0;

static int16_t  *g_wav_cap_buf = NULL;
static uint32_t  g_wav_cap_max_frames = 0;
static uint32_t  g_wav_cap_frames = 0;
static uint32_t  g_wav_cap_nonzero_frames = 0;
static uint32_t  g_wav_cap_voc_frames = 0;
static int       g_wav_cap_active = 0;

static double dsa_now_ms(void) {
    return emscripten_get_now();
}

extern "C" void dsa_platform_ton_log(const char *msg) {
    (void)msg;
}

static void dsa_cd_stream_close_locked(void) {
    if (g_vorb) {
        stb_vorbis_close(g_vorb);
        g_vorb = NULL;
    }
    if (g_vorb_mem && g_vorb_mem_owned) {
        free(g_vorb_mem);
    }
    g_vorb_mem = NULL;
    g_vorb_mem_owned = 0;
    g_cd_ring_read = 0;
    g_cd_ring_write = 0;
    g_cd_ring_count = 0;
    g_vorb_prev_valid = 0;
    g_vorb_resample_pos_fp = 0;
}

static void dsa_cd_stream_refill_locked(uint32_t max_out_frames, double max_work_ms) {
    if (!g_vorb || !g_playing) return;

    double t_start = (max_work_ms > 0.0) ? dsa_now_ms() : 0.0;
    uint32_t produced = 0;
    int16_t raw[CD_DECODE_CHUNK_FRAMES * 2];

    uint64_t step_fp = ((uint64_t)(uint32_t)g_vorb_rate << 32) / (uint64_t)DSA_AUDIO_FREQ;

    while (g_cd_ring_count < CD_RING_FRAMES && produced < max_out_frames) {
        if (max_work_ms > 0.0 && produced >= 512) {
            if ((dsa_now_ms() - t_start) >= max_work_ms) break;
        }
        uint32_t space = CD_RING_FRAMES - g_cd_ring_count;
        uint32_t want = max_out_frames - produced;
        if (want > space) want = space;
        if (want > CD_DECODE_CHUNK_FRAMES) want = CD_DECODE_CHUNK_FRAMES;

        int got = stb_vorbis_get_samples_short_interleaved(g_vorb, 2, raw, (int)want * 2);
        if (got <= 0) {
            stb_vorbis_seek_start(g_vorb);
            g_vorb_prev_valid = 0;
            g_vorb_resample_pos_fp = 0;
            got = stb_vorbis_get_samples_short_interleaved(g_vorb, 2, raw, (int)want * 2);
            if (got <= 0) break;
        }

        if (g_vorb_rate == DSA_AUDIO_FREQ) {
            for (int i = 0; i < got; ++i) {
                uint32_t w = g_cd_ring_write;
                g_cd_ring[w * 2 + 0] = raw[i * 2 + 0];
                g_cd_ring[w * 2 + 1] = raw[i * 2 + 1];
                g_cd_ring_write = (w + 1) % CD_RING_FRAMES;
            }
            g_cd_ring_count += (uint32_t)got;
            g_decoded_samples += (uint32_t)got;
            produced += (uint32_t)got;
        } else {
            int idx = 0;
            if (!g_vorb_prev_valid) {
                g_vorb_prev_l = raw[0];
                g_vorb_prev_r = raw[1];
                g_vorb_prev_valid = 1;
                g_vorb_resample_pos_fp = 0;
            }
            while (idx < got && g_cd_ring_count < CD_RING_FRAMES) {
                int16_t cur_l = raw[idx * 2 + 0];
                int16_t cur_r = raw[idx * 2 + 1];
                while (g_vorb_resample_pos_fp < (1ULL << 32) && g_cd_ring_count < CD_RING_FRAMES) {
                    uint32_t frac = (uint32_t)(g_vorb_resample_pos_fp >> 16);
                    int32_t l = g_vorb_prev_l + (((int32_t)(cur_l - g_vorb_prev_l) * (int32_t)frac) >> 16);
                    int32_t r = g_vorb_prev_r + (((int32_t)(cur_r - g_vorb_prev_r) * (int32_t)frac) >> 16);
                    uint32_t w = g_cd_ring_write;
                    g_cd_ring[w * 2 + 0] = (int16_t)l;
                    g_cd_ring[w * 2 + 1] = (int16_t)r;
                    g_cd_ring_write = (w + 1) % CD_RING_FRAMES;
                    g_cd_ring_count++;
                    g_decoded_samples++;
                    produced++;
                    g_vorb_resample_pos_fp += step_fp;
                }
                g_vorb_resample_pos_fp -= (1ULL << 32);
                g_vorb_prev_l = cur_l;
                g_vorb_prev_r = cur_r;
                idx++;
            }
        }
    }
}

extern "C" void dsa_cd_stream_pump(double max_work_ms) {
    if (!g_audio_dev || !g_playing || !g_vorb) return;
    SDL_LockAudioDevice(g_audio_dev);
    if (g_playing && g_vorb && g_cd_ring_count < CD_RING_FRAMES) {
        uint32_t missing = CD_RING_FRAMES - g_cd_ring_count;
        uint32_t chunk = (missing > 8192) ? 8192 : missing;
        dsa_cd_stream_refill_locked(chunk, max_work_ms);
    }
    SDL_UnlockAudioDevice(g_audio_dev);
}

static int g_master_volume = 80; /* 0..100, nur vom Lautstaerke-Regler der Webseite gesetzt */
static void dsa_audio_mixer_callback(void *userdata, Uint8 *stream, int len) {
    (void)userdata;
    /* Immer zuerst mit Stille fuellen (B7 / W3: Stille bei Unterlauf statt alten Puffer zu wiederholen) */
    memset(stream, 0, (size_t)len);

    int frames = len / (2 * (int)sizeof(int16_t));
    int16_t *out = (int16_t *)stream;
    g_stat_audio_frames += (uint32_t)frames;

    if (g_playing && g_vorb) {
        if (g_cd_ring_count < (uint32_t)frames) {
            dsa_cd_stream_refill_locked((uint32_t)frames * 2u, 3.0);
        }
        int vol = g_volume;
        if (vol < 0) vol = 0;
        if (vol > 100) vol = 100;

        uint32_t avail = g_cd_ring_count;
        uint32_t to_read = ((uint32_t)frames <= avail) ? (uint32_t)frames : avail;
        if (to_read < (uint32_t)frames) {
            g_stat_cd_underruns++;
        }

        uint32_t rpos = g_cd_ring_read;
        for (uint32_t i = 0; i < to_read; ++i) {
            int32_t l = ((int32_t)g_cd_ring[rpos * 2 + 0] * vol) / 100;
            int32_t r = ((int32_t)g_cd_ring[rpos * 2 + 1] * vol) / 100;
            if (l > 32767) l = 32767; else if (l < -32768) l = -32768;
            if (r > 32767) r = 32767; else if (r < -32768) r = -32768;
            int al = l < 0 ? -l : l;
            if (al > g_peak) g_peak = al;
            out[i * 2 + 0] = (int16_t)l;
            out[i * 2 + 1] = (int16_t)r;
            rpos = (rpos + 1) % CD_RING_FRAMES;
        }
        g_cd_ring_read = rpos;
        g_cd_ring_count -= to_read;
    }

    uint32_t voc_mixed_this_cb = 0;
    if (g_voc && g_voc_pos < g_voc_len) {
        int sfx = g_sfx_volume;
        if (sfx < 0) sfx = 0;
        if (sfx > 100) sfx = 100;
        uint32_t step = g_voc_speed_mult ? g_voc_speed_mult : 1u;
        for (int i = 0; i < frames && g_voc_pos < g_voc_len; ++i) {
            int32_t s = ((int32_t)g_voc[g_voc_pos] * sfx) / 100;
            g_voc_pos += step;
            if (g_voc_pos > g_voc_len) g_voc_pos = g_voc_len;
            if (s != 0) voc_mixed_this_cb++;
            int32_t l = (int32_t)out[i * 2 + 0] + s;
            int32_t r = (int32_t)out[i * 2 + 1] + s;
            if (l > 32767) l = 32767; else if (l < -32768) l = -32768;
            if (r > 32767) r = 32767; else if (r < -32768) r = -32768;
            out[i * 2 + 0] = (int16_t)l;
            out[i * 2 + 1] = (int16_t)r;
        }
    }
    g_stat_voc_mixed_frames += voc_mixed_this_cb;

    /* Browser-Gesamtlautstaerke (Regler auf der Seite), unabhaengig von der Spiel-eigenen Lautstaerke */
    if (g_master_volume < 100) {
        int mv = g_master_volume < 0 ? 0 : g_master_volume;
        for (int i = 0; i < frames * 2; ++i) out[i] = (int16_t)(((int32_t)out[i] * mv) / 100);
    }

    uint32_t nz = 0;
    for (int i = 0; i < frames; ++i) {
        if (out[i * 2 + 0] != 0 || out[i * 2 + 1] != 0) nz++;
    }
    g_stat_nonzero_frames += nz;

    if (g_wav_cap_active && g_wav_cap_buf && g_wav_cap_frames < g_wav_cap_max_frames) {
        uint32_t space = g_wav_cap_max_frames - g_wav_cap_frames;
        uint32_t to_copy = ((uint32_t)frames <= space) ? (uint32_t)frames : space;
        memcpy(g_wav_cap_buf + g_wav_cap_frames * 2, out, (size_t)to_copy * 2 * sizeof(int16_t));
        for (uint32_t i = 0; i < to_copy; ++i) {
            if (out[i * 2 + 0] != 0 || out[i * 2 + 1] != 0) g_wav_cap_nonzero_frames++;
        }
        g_wav_cap_voc_frames += (voc_mixed_this_cb <= to_copy) ? voc_mixed_this_cb : to_copy;
        g_wav_cap_frames += to_copy;
    }
}

static void dsa_audio_ensure_init(void) {
    if (g_audio_initialized) return;
    g_audio_initialized = 1;
    if ((SDL_WasInit(SDL_INIT_AUDIO) & SDL_INIT_AUDIO) == 0) {
        if (SDL_InitSubSystem(SDL_INIT_AUDIO) != 0) {
            return;
        }
    }
    SDL_AudioSpec want, have;
    SDL_zero(want);
    want.freq = DSA_AUDIO_FREQ;
    want.format = AUDIO_S16LSB;
    want.channels = 2;
    want.samples = 4096; /* Browser-Audiopuffer = 4096 Frames (~93 ms bei 44,1 kHz) */
    want.callback = dsa_audio_mixer_callback;
    g_audio_dev = SDL_OpenAudioDevice(NULL, 0, &want, &have, 0);
    if (g_audio_dev != 0) {
        SDL_PauseAudioDevice(g_audio_dev, 0);
    }
}

static int dsa_load_track_ogg_bytes(int track_no, uint8_t **out_data, size_t *out_size, int *out_owned) {
    *out_data = NULL;
    *out_size = 0;
    *out_owned = 0;
    if (track_no <= 0 || track_no >= 32) return 0;

    if (g_cd_track_ogg_cache[current_disc() - 1][track_no].data && g_cd_track_ogg_cache[current_disc() - 1][track_no].size > 0) {
        *out_data = g_cd_track_ogg_cache[current_disc() - 1][track_no].data;
        *out_size = g_cd_track_ogg_cache[current_disc() - 1][track_no].size;
        *out_owned = 0;
        return 1;
    }

    const char *dir = dsa_platform_get_gamedir();
    const char *base = (dir && dir[0]) ? dir : "/spiel";
    const bool shared = (track_no >= 5 && track_no <= 12) || (track_no >= 18 && track_no <= 21);
    FILE *fp = NULL;
    const char *names[] = { "TRACK%02d.OGG", "Track%02d.ogg", "track%02d.ogg" };
    int cd = current_disc();
    for (int i = 0; i <= (int)shared && !fp; ++i, cd = 3 - cd) {
        for (int j = 0; j < 3 && !fp; ++j) {
            char name[32], path[1024];
            snprintf(name, sizeof(name), names[j], track_no);
            snprintf(path, sizeof(path), "%s/MUSIC/%s%s", base, cd == 2 ? "CD2/" : "", name);
            fp = fopen(path, "rb");
        }
    }
    if (!fp) return 0;

    fseek(fp, 0, SEEK_END);
    long fsz = ftell(fp);
    fseek(fp, 0, SEEK_SET);
    if (fsz <= 0) {
        fclose(fp);
        return 0;
    }
    uint8_t *buf = (uint8_t *)malloc((size_t)fsz);
    if (!buf) {
        fclose(fp);
        return 0;
    }
    size_t got = fread(buf, 1, (size_t)fsz, fp);
    fclose(fp);
    if (got != (size_t)fsz) {
        free(buf);
        return 0;
    }
    g_cd_track_ogg_cache[current_disc() - 1][track_no].data = buf;
    g_cd_track_ogg_cache[current_disc() - 1][track_no].size = (size_t)fsz;
    *out_data = buf;
    *out_size = (size_t)fsz;
    *out_owned = 0;
    return 1;
}

extern "C" int dsa_platform_play_cd_track(int track_no) {
    dsa_audio_ensure_init();
    if (playing_disc == current_disc() && track_no == g_track && g_playing && g_vorb) {
        return 1;
    }

    double t0 = dsa_now_ms();
    uint8_t *ogg_bytes = NULL;
    size_t   ogg_size = 0;
    int      ogg_owned = 0;
    if (!dsa_load_track_ogg_bytes(track_no, &ogg_bytes, &ogg_size, &ogg_owned)) {
        return 0;
    }

    int err = 0;
    stb_vorbis *v = stb_vorbis_open_memory(ogg_bytes, (int)ogg_size, &err, NULL);
    if (!v) {
        if (ogg_owned && ogg_bytes) free(ogg_bytes);
        return 0;
    }
    stb_vorbis_info info = stb_vorbis_get_info(v);
    int v_rate = (info.sample_rate > 0) ? (int)info.sample_rate : DSA_AUDIO_FREQ;
    int v_ch   = (info.channels > 0) ? info.channels : 2;

    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    dsa_cd_stream_close_locked();
    g_vorb = v;
    g_vorb_mem = ogg_bytes;
    g_vorb_mem_owned = ogg_owned;
    g_vorb_rate = v_rate;
    g_vorb_channels = v_ch;
    playing_disc = current_disc();
    g_track = track_no;
    g_playing = 1;
    g_decoded_samples = 0;
    g_peak = 0;
    g_stat_cd_tracks++;

    /* Initiale Vorbefuellung (~0,37 s = 16384 Frames, gedeckelt auf max. 8 ms Arbeitszeit) */
    dsa_cd_stream_refill_locked(16384, 8.0);
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);

    double dt = dsa_now_ms() - t0;
    g_stat_last_switch_block_ms = dt;
    if (dt > g_stat_max_switch_block_ms) {
        g_stat_max_switch_block_ms = dt;
    }
    return 1;
}

extern "C" void dsa_platform_stop_cd_audio(void) {
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    dsa_cd_stream_close_locked();
    g_playing = 0;
    g_track = 0;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
}

extern "C" int dsa_platform_cd_is_playing(void) {
    return g_playing;
}

extern "C" void dsa_platform_set_music_volume(int vol_0_100) {
    if (vol_0_100 < 0) vol_0_100 = 0;
    if (vol_0_100 > 100) vol_0_100 = 100;
    g_volume = vol_0_100;
}

extern "C" void dsa_platform_set_sfx_volume(int vol_0_100) {
    if (vol_0_100 < 0) vol_0_100 = 0;
    if (vol_0_100 > 100) vol_0_100 = 100;
    g_sfx_volume = vol_0_100;
}

extern "C" int dsa_platform_get_music_volume(void) { return g_volume; }
extern "C" int dsa_platform_get_sfx_volume(void) { return g_sfx_volume; }
extern "C" int dsa_platform_cd_track(void) { return g_track; }
extern "C" uint32_t dsa_platform_cd_decoded(void) { return g_decoded_samples; }
extern "C" int dsa_platform_cd_peak(void) { return g_peak; }
extern "C" int dsa_platform_voc_plays(void) { return (int)g_stat_voc_plays; }

extern "C" void dsa_platform_voc_begin_load(int active) {
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    g_voc_loading = active ? 1 : 0;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
}

extern "C" int dsa_platform_submit_voc_chunk(const unsigned char *data, uint32_t len) {
    dsa_audio_ensure_init();
    if (!data || len == 0) {
        g_voc_loading = 0;
        return 0;
    }
    int fresh = (len >= 26 && memcmp(data, "Creative Voice File\x1a", 20) == 0);
    if (fresh) {
        g_voc_loading = 1;
        uint16_t hdr_size = (uint16_t)data[20] | ((uint16_t)data[21] << 8);
        if (hdr_size < 20 || hdr_size + 6 > len) {
            g_voc_loading = 0;
            return 0;
        }
        uint32_t src_rate = 11025;
        int rate_from_type8 = 0;
        uint32_t scan = hdr_size;
        uint32_t pcm_off = 0;
        uint32_t total_raw = 0;
        while (scan + 4 <= len) {
            uint8_t bt = data[scan];
            if (bt == 0) break;
            uint32_t blen = (uint32_t)data[scan + 1] | ((uint32_t)data[scan + 2] << 8) | ((uint32_t)data[scan + 3] << 16);
            if (bt == 8 && blen >= 4 && scan + 8 <= len) {
                uint16_t tc = (uint16_t)data[scan + 4] | ((uint16_t)data[scan + 5] << 8);
                if (tc < 65535) {
                    src_rate = 256000000u / (65536u - (uint32_t)tc);
                    rate_from_type8 = 1;
                }
                scan += 4 + blen;
            } else if (bt == 1 && blen > 2 && scan + 6 <= len) {
                if (!rate_from_type8) {
                    uint8_t sr_div = data[scan + 4];
                    if (sr_div < 255) src_rate = 1000000u / (256u - (uint32_t)sr_div);
                }
                pcm_off = scan + 6;
                total_raw = blen - 2;
                break;
            } else {
                break;
            }
        }
        if (pcm_off == 0 || total_raw == 0 || src_rate < 1000) {
            g_voc_loading = 0;
            return 0;
        }
        if (total_raw > 1024u * 1024u) total_raw = 1024u * 1024u;

        if (total_raw > g_voc_raw_cap) {
            uint8_t *grown = (uint8_t *)realloc(g_voc_raw, total_raw);
            if (!grown) {
                g_voc_loading = 0;
                return 0;
            }
            g_voc_raw = grown;
            g_voc_raw_cap = total_raw;
        }
        uint32_t avail_raw = (len > pcm_off) ? (len - pcm_off) : 0;
        if (avail_raw > total_raw) avail_raw = total_raw;
        if (avail_raw > 0) {
            memcpy(g_voc_raw, data + pcm_off, avail_raw);
        }
        g_voc_raw_len = avail_raw;
        g_voc_raw_expected = total_raw;
        g_voc_src_rate = src_rate;

        uint32_t total_out_cap = (uint32_t)(((uint64_t)total_raw * DSA_AUDIO_FREQ + src_rate - 1) / src_rate) + 64u;
        int16_t *new_pcm = (int16_t *)malloc((size_t)total_out_cap * sizeof(int16_t));
        if (!new_pcm) {
            g_voc_loading = 0;
            return 0;
        }

        uint32_t out_count = (uint32_t)(((uint64_t)avail_raw * DSA_AUDIO_FREQ) / src_rate);
        if (out_count > total_out_cap) out_count = total_out_cap;
        for (uint32_t i = 0; i < out_count; ++i) {
            uint32_t src_idx = (uint32_t)(((uint64_t)i * src_rate) / DSA_AUDIO_FREQ);
            if (src_idx >= avail_raw) src_idx = avail_raw - 1;
            new_pcm[i] = (int16_t)(((int)g_voc_raw[src_idx] - 128) * 256);
        }

        if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
        if (g_voc) free(g_voc);
        g_voc = new_pcm;
        g_voc_cap = total_out_cap;
        g_voc_len = out_count;
        g_voc_pos = 0;
        g_voc_loading = 0;
        g_stat_voc_plays++;
        g_stat_voc_samples += out_count;
        if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
        return 1;
    } else {
        if (!g_voc || !g_voc_raw || g_voc_raw_len == 0 || g_voc_raw_len >= g_voc_raw_expected) return 0;
        uint32_t rem = g_voc_raw_expected - g_voc_raw_len;
        uint32_t take = (len <= rem) ? len : rem;
        if (take == 0) return 1;
        memcpy(g_voc_raw + g_voc_raw_len, data, take);
        uint32_t new_raw_len = g_voc_raw_len + take;
        uint32_t old_out_len = g_voc_len;
        uint32_t new_out_len = (uint32_t)(((uint64_t)new_raw_len * DSA_AUDIO_FREQ) / g_voc_src_rate);
        if (new_out_len > g_voc_cap) new_out_len = g_voc_cap;

        for (uint32_t i = old_out_len; i < new_out_len; ++i) {
            uint32_t src_idx = (uint32_t)(((uint64_t)i * g_voc_src_rate) / DSA_AUDIO_FREQ);
            if (src_idx >= new_raw_len) src_idx = new_raw_len - 1;
            g_voc[i] = (int16_t)(((int)g_voc_raw[src_idx] - 128) * 256);
        }

        if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
        g_voc_raw_len = new_raw_len;
        g_voc_len = new_out_len;
        if (new_out_len > old_out_len) {
            g_stat_voc_samples += (new_out_len - old_out_len);
        }
        if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
        return 1;
    }
}

extern "C" int dsa_platform_play_voc(const unsigned char *voc_data, uint32_t voc_len) {
    g_voc_raw_len = 0;
    g_voc_raw_expected = 0;
    return dsa_platform_submit_voc_chunk(voc_data, voc_len);
}

extern "C" int dsa_platform_voc_is_playing(void) {
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    int active = (g_voc_loading || (g_voc != NULL && (g_voc_pos < g_voc_len || g_voc_raw_len < g_voc_raw_expected))) ? 1 : 0;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
    return active;
}

extern "C" void dsa_platform_stop_voc(void) {
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    if (g_voc) {
        free(g_voc);
        g_voc = NULL;
    }
    g_voc_len = 0;
    g_voc_cap = 0;
    g_voc_pos = 0;
    g_voc_raw_len = 0;
    g_voc_raw_expected = 0;
    g_voc_loading = 0;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
}

extern "C" int dsa_platform_get_music_mode(void) { return 0; }
extern "C" void dsa_platform_set_music_mode(int mode) { (void)mode; }
extern "C" uint32_t dsa_web_get_audio_frames(void) { return g_stat_audio_frames; }
extern "C" uint32_t dsa_web_get_audio_callbacks(void) { return g_stat_audio_frames; }
extern "C" uint32_t dsa_web_get_nonzero_frames(void) { return g_stat_nonzero_frames; }
extern "C" uint32_t dsa_web_get_voc_mixed_frames(void) { return g_stat_voc_mixed_frames; }
extern "C" uint32_t dsa_web_get_voc_samples(void) { return g_stat_voc_samples; }
extern "C" uint32_t dsa_web_get_music_notes(void) { return g_stat_cd_tracks; }
extern "C" int dsa_web_get_current_track(void) { return g_track; }
extern "C" uint32_t dsa_web_get_voc_plays(void) { return g_stat_voc_plays; }
extern "C" uint32_t dsa_web_get_audio_underruns(void) { return g_stat_cd_underruns; }
extern "C" double dsa_web_get_max_switch_block_ms(void) { return g_stat_max_switch_block_ms; }
extern "C" double dsa_web_get_last_switch_block_ms(void) { return g_stat_last_switch_block_ms; }
extern "C" void dsa_web_reset_audio_perf_stats(void) {
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    g_stat_cd_underruns = 0;
    g_stat_max_switch_block_ms = 0.0;
    g_stat_last_switch_block_ms = 0.0;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
}
extern "C" int dsa_web_start_wav_capture(uint32_t max_frames) {
    dsa_audio_ensure_init();
    if (max_frames == 0) max_frames = DSA_AUDIO_FREQ * 10u;
    if (max_frames > DSA_AUDIO_FREQ * 120u) max_frames = DSA_AUDIO_FREQ * 120u;
    int16_t *nbuf = (int16_t *)malloc((size_t)max_frames * 2 * sizeof(int16_t));
    if (!nbuf) return 0;
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    if (g_wav_cap_buf) free(g_wav_cap_buf);
    g_wav_cap_buf = nbuf;
    g_wav_cap_max_frames = max_frames;
    g_wav_cap_frames = 0;
    g_wav_cap_nonzero_frames = 0;
    g_wav_cap_voc_frames = 0;
    g_wav_cap_active = 1;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
    return 1;
}
extern "C" uint32_t dsa_web_get_wav_capture_frames(void) { return g_wav_cap_frames; }
extern "C" uint32_t dsa_web_get_wav_capture_nonzero_frames(void) { return g_wav_cap_nonzero_frames; }
extern "C" uint32_t dsa_web_get_wav_capture_voc_frames(void) { return g_wav_cap_voc_frames; }
extern "C" uint32_t dsa_web_stop_wav_capture(const char *vfs_path) {
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    g_wav_cap_active = 0;
    uint32_t frames = g_wav_cap_frames;
    int16_t *buf = g_wav_cap_buf;
    g_wav_cap_buf = NULL;
    g_wav_cap_max_frames = 0;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);

    if (buf && frames > 0 && vfs_path && vfs_path[0]) {
        FILE *fp = fopen(vfs_path, "wb");
        if (fp) {
            uint32_t data_bytes = frames * 2u * (uint32_t)sizeof(int16_t);
            uint8_t hdr[44];
            memset(hdr, 0, sizeof(hdr));
            memcpy(hdr, "RIFF", 4);
            uint32_t chunk = 36u + data_bytes;
            memcpy(hdr + 4, &chunk, 4);
            memcpy(hdr + 8, "WAVEfmt ", 8);
            uint32_t fmt_size = 16;
            memcpy(hdr + 16, &fmt_size, 4);
            uint16_t audio_fmt = 1, ch = 2, bits = 16, align = 4;
            uint32_t rate = DSA_AUDIO_FREQ;
            uint32_t byte_rate = rate * 4u;
            memcpy(hdr + 20, &audio_fmt, 2);
            memcpy(hdr + 22, &ch, 2);
            memcpy(hdr + 24, &rate, 4);
            memcpy(hdr + 28, &byte_rate, 4);
            memcpy(hdr + 32, &align, 2);
            memcpy(hdr + 34, &bits, 2);
            memcpy(hdr + 36, "data", 4);
            memcpy(hdr + 40, &data_bytes, 4);
            fwrite(hdr, 1, 44, fp);
            fwrite(buf, sizeof(int16_t), (size_t)frames * 2u, fp);
            fclose(fp);
        }
    }
    if (buf) free(buf);
    return frames;
}
extern "C" void dsa_web_set_volume(int pct) {
    if (pct < 0) pct = 0;
    if (pct > 100) pct = 100;
    if (g_audio_dev) SDL_LockAudioDevice(g_audio_dev);
    g_master_volume = pct;
    if (g_audio_dev) SDL_UnlockAudioDevice(g_audio_dev);
}
extern "C" int dsa_web_get_volume(void) { return g_master_volume; }

#else /* !_EMSCRIPTEN__ */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <mmsystem.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

extern "C" {
#define STB_VORBIS_HEADER_ONLY
#include "stb_vorbis.c"
}

#include "dsa_platform.h"

enum { CD_BUFS = 4, CD_FRAMES = 2048 };

static CRITICAL_SECTION g_cd_lock;
static int g_cd_lock_ready = 0;
static HWAVEOUT g_wave = NULL;
static WAVEHDR g_hdr[CD_BUFS];
static int16_t g_pcm[CD_BUFS][CD_FRAMES * 2];
static stb_vorbis *g_vorb = NULL;
static int g_channels = 2;
static int g_rate = 44100;
static int g_playing = 0;
static int g_volume = 100; /* 0..100 wie CD::volume */
static int g_sfx_volume = 100;
static int g_track = 0;
static uint32_t g_decoded_samples = 0;
static int g_peak = 0;
static int16_t *g_voc = NULL;
static uint32_t g_voc_len = 0;
static uint32_t g_voc_pos = 0;
static int g_voc_plays = 0;
static int g_pending_submit = 0;
static int g_voc_dumped = 0;
static volatile int g_wave_closing = 0;

static void ton_log(const char *msg) {
    const char *path = getenv("DSA_TON_LOG");
    if (!path || !path[0] || !msg) return;
    FILE *fp = fopen(path, "a");
    if (!fp) return;
    fprintf(fp, "%s\n", msg);
    fclose(fp);
}

extern "C" void dsa_platform_ton_log(const char *msg) {
    ton_log(msg);
}

static void cd_lock(void) {
    if (!g_cd_lock_ready) {
        InitializeCriticalSection(&g_cd_lock);
        g_cd_lock_ready = 1;
    }
    EnterCriticalSection(&g_cd_lock);
}

static void cd_unlock(void) {
    LeaveCriticalSection(&g_cd_lock);
}

static void apply_volume(int16_t *dst, const int16_t *src, int n) {
    int vol = g_volume;
    if (vol < 0) vol = 0;
    if (vol > 100) vol = 100;
    for (int i = 0; i < n; ++i) {
        int s = (int)src[i] * vol / 100;
        if (s > 32767) s = 32767;
        if (s < -32768) s = -32768;
        int a = s < 0 ? -s : s;
        if (a > g_peak) g_peak = a;
        dst[i] = (int16_t)s;
    }
}

static void fill_buffer(int16_t *dst) {
    int16_t tmp[CD_FRAMES * 2];
    int got = 0;
    if (g_vorb) {
        got = stb_vorbis_get_samples_short_interleaved(g_vorb, 2, tmp, CD_FRAMES * 2);
        if (got <= 0) {
            stb_vorbis_seek_start(g_vorb);
            got = stb_vorbis_get_samples_short_interleaved(g_vorb, 2, tmp, CD_FRAMES * 2);
        }
    }
    if (got < 0) got = 0;
    if (got < CD_FRAMES) {
        memset(tmp + got * 2, 0, (size_t)(CD_FRAMES - got) * 2 * sizeof(int16_t));
    }
    g_decoded_samples += (uint32_t)got;
    apply_volume(dst, tmp, CD_FRAMES * 2);
    if (g_voc && g_voc_pos < g_voc_len) {
        int sfx = g_sfx_volume;
        if (sfx < 0) sfx = 0;
        if (sfx > 100) sfx = 100;
        for (int i = 0; i < CD_FRAMES && g_voc_pos < g_voc_len; ++i) {
            int s = (int)g_voc[g_voc_pos++] * sfx / 100;
            int l = (int)dst[i * 2] + s;
            int r = (int)dst[i * 2 + 1] + s;
            if (l > 32767) l = 32767;
            if (l < -32768) l = -32768;
            if (r > 32767) r = 32767;
            if (r < -32768) r = -32768;
            dst[i * 2] = (int16_t)l;
            dst[i * 2 + 1] = (int16_t)r;
        }
        if (g_voc_pos >= g_voc_len) {
            free(g_voc);
            g_voc = NULL;
            g_voc_len = 0;
            g_voc_pos = 0;
        }
    }
}

static void CALLBACK wave_proc(HWAVEOUT, UINT msg, DWORD_PTR, DWORD_PTR p1, DWORD_PTR) {
    if (msg != WOM_DONE || g_wave_closing) return;
    WAVEHDR *hdr = (WAVEHDR *)p1;
    HWAVEOUT wave = NULL;
    cd_lock();
    if (!g_wave_closing && g_playing && g_wave && hdr) {
        fill_buffer((int16_t *)hdr->lpData);
        wave = g_wave;
    }
    cd_unlock();
    if (wave && !g_wave_closing)
        waveOutWrite(wave, hdr, sizeof(WAVEHDR));
}

static void close_wave(void) {
    HWAVEOUT wave = g_wave;
    stb_vorbis *vorb = g_vorb;
    g_wave = NULL;
    g_vorb = NULL;
    g_playing = 0;
    g_pending_submit = 0;
    g_wave_closing = 1;
    cd_unlock();
    if (wave) {
        waveOutReset(wave);
        for (int i = 0; i < CD_BUFS; ++i) {
            if (g_hdr[i].dwFlags & WHDR_PREPARED)
                waveOutUnprepareHeader(wave, &g_hdr[i], sizeof(WAVEHDR));
        }
        waveOutClose(wave);
    }
    if (vorb)
        stb_vorbis_close(vorb);
    cd_lock();
    g_wave_closing = 0;
}

static void ensure_wave_locked(void) {
    if (g_wave || g_playing) return;
    if (g_rate <= 0) g_rate = 44100;
    WAVEFORMATEX fmt;
    memset(&fmt, 0, sizeof(fmt));
    fmt.wFormatTag = WAVE_FORMAT_PCM;
    fmt.nChannels = 2;
    fmt.nSamplesPerSec = (DWORD)g_rate;
    fmt.wBitsPerSample = 16;
    fmt.nBlockAlign = 4;
    fmt.nAvgBytesPerSec = (DWORD)g_rate * 4u;
    if (waveOutOpen(&g_wave, WAVE_MAPPER, &fmt, (DWORD_PTR)wave_proc, 0, CALLBACK_FUNCTION) != MMSYSERR_NOERROR) {
        g_wave = NULL;
        g_playing = 1;
        return;
    }
    g_playing = 1;
    for (int i = 0; i < CD_BUFS; ++i) {
        memset(&g_hdr[i], 0, sizeof(g_hdr[i]));
        fill_buffer(g_pcm[i]);
        g_hdr[i].lpData = (LPSTR)g_pcm[i];
        g_hdr[i].dwBufferLength = sizeof(g_pcm[i]);
        waveOutPrepareHeader(g_wave, &g_hdr[i], sizeof(WAVEHDR));
    }
    g_pending_submit = 1;
}

static void submit_pending(void) {
    if (!g_pending_submit || !g_wave) {
        g_pending_submit = 0;
        return;
    }
    g_pending_submit = 0;
    for (int i = 0; i < CD_BUFS; ++i)
        waveOutWrite(g_wave, &g_hdr[i], sizeof(WAVEHDR));
}

static void write_probe_wav(const char *path) {
    if (!path || !path[0] || !g_vorb) return;
    FILE *fp = fopen(path, "wb");
    if (!fp) return;
    const int seconds = 2;
    const int frames = g_rate * seconds;
    const int data_bytes = frames * 2 * (int)sizeof(int16_t);
    uint8_t hdr[44];
    memset(hdr, 0, sizeof(hdr));
    memcpy(hdr, "RIFF", 4);
    uint32_t chunk = 36u + (uint32_t)data_bytes;
    memcpy(hdr + 4, &chunk, 4);
    memcpy(hdr + 8, "WAVEfmt ", 8);
    uint32_t fmt_size = 16;
    memcpy(hdr + 16, &fmt_size, 4);
    uint16_t audio_fmt = 1, ch = 2, bits = 16;
    uint32_t rate = (uint32_t)g_rate;
    uint32_t byte_rate = rate * 4u;
    uint16_t align = 4;
    memcpy(hdr + 20, &audio_fmt, 2);
    memcpy(hdr + 22, &ch, 2);
    memcpy(hdr + 24, &rate, 4);
    memcpy(hdr + 28, &byte_rate, 4);
    memcpy(hdr + 32, &align, 2);
    memcpy(hdr + 34, &bits, 2);
    memcpy(hdr + 36, "data", 4);
    uint32_t dsz = (uint32_t)data_bytes;
    memcpy(hdr + 40, &dsz, 4);
    fwrite(hdr, 1, 44, fp);
    int left = frames;
    int16_t block[1024 * 2];
    while (left > 0) {
        int n = left > 1024 ? 1024 : left;
        int got = stb_vorbis_get_samples_short_interleaved(g_vorb, 2, block, n * 2);
        if (got <= 0) break;
        apply_volume(block, block, got * 2);
        fwrite(block, sizeof(int16_t), (size_t)got * 2, fp);
        left -= got;
    }
    fclose(fp);
    stb_vorbis_seek_start(g_vorb);
}

extern "C" int dsa_platform_play_cd_track(int track_no) {
    cd_lock();
    close_wave();
    g_track = track_no;
    g_decoded_samples = 0;
    g_peak = 0;
    const char *dir = dsa_platform_get_gamedir();
    char path[1024];
    snprintf(path, sizeof(path), "%s\\MUSIC\\Track%02d.ogg", dir && dir[0] ? dir : ".", track_no);
    int err = 0;
    g_vorb = stb_vorbis_open_filename(path, &err, NULL);
    if (!g_vorb) {
        snprintf(path, sizeof(path), "%s/MUSIC/Track%02d.ogg", dir && dir[0] ? dir : ".", track_no);
        g_vorb = stb_vorbis_open_filename(path, &err, NULL);
    }
    if (!g_vorb) {
        cd_unlock();
        ton_log("cd_fehlt");
        return 0;
    }
    stb_vorbis_info info = stb_vorbis_get_info(g_vorb);
    g_rate = info.sample_rate > 0 ? (int)info.sample_rate : 44100;
    g_channels = info.channels > 0 ? info.channels : 2;
    const char *dump = getenv("DSA_DUMP_WAV");
    if (dump && dump[0]) write_probe_wav(dump);

    WAVEFORMATEX fmt;
    memset(&fmt, 0, sizeof(fmt));
    fmt.wFormatTag = WAVE_FORMAT_PCM;
    fmt.nChannels = 2;
    fmt.nSamplesPerSec = (DWORD)g_rate;
    fmt.wBitsPerSample = 16;
    fmt.nBlockAlign = 4;
    fmt.nAvgBytesPerSec = (DWORD)g_rate * 4;
    if (waveOutOpen(&g_wave, WAVE_MAPPER, &fmt, (DWORD_PTR)wave_proc, 0, CALLBACK_FUNCTION) != MMSYSERR_NOERROR) {
        g_wave = NULL;
        g_playing = 1;
        cd_unlock();
        char msg[80];
        snprintf(msg, sizeof(msg), "cd track=%d rate=%d geraet=0", track_no, g_rate);
        ton_log(msg);
        return 1;
    }
    g_playing = 1;
    for (int i = 0; i < CD_BUFS; ++i) {
        memset(&g_hdr[i], 0, sizeof(g_hdr[i]));
        fill_buffer(g_pcm[i]);
        g_hdr[i].lpData = (LPSTR)g_pcm[i];
        g_hdr[i].dwBufferLength = sizeof(g_pcm[i]);
        waveOutPrepareHeader(g_wave, &g_hdr[i], sizeof(WAVEHDR));
    }
    cd_unlock();
    for (int i = 0; i < CD_BUFS; ++i)
        waveOutWrite(g_wave, &g_hdr[i], sizeof(WAVEHDR));
    char msg[80];
    snprintf(msg, sizeof(msg), "cd track=%d rate=%d geraet=1", track_no, g_rate);
    ton_log(msg);
    return 1;
}

extern "C" void dsa_platform_stop_cd_audio(void) {
    cd_lock();
    close_wave();
    g_track = 0;
    cd_unlock();
}

extern "C" int dsa_platform_cd_is_playing(void) {
    return g_playing;
}

extern "C" void dsa_platform_set_music_volume(int vol_0_100) {
    if (vol_0_100 < 0) vol_0_100 = 0;
    if (vol_0_100 > 100) vol_0_100 = 100;
    g_volume = vol_0_100;
}

extern "C" int dsa_platform_cd_track(void) { return g_track; }
extern "C" uint32_t dsa_platform_cd_decoded(void) { return g_decoded_samples; }
extern "C" int dsa_platform_cd_peak(void) { return g_peak; }
extern "C" int dsa_platform_voc_plays(void) { return g_voc_plays; }

extern "C" void dsa_platform_set_sfx_volume(int vol_0_100) {
    if (vol_0_100 < 0) vol_0_100 = 0;
    if (vol_0_100 > 100) vol_0_100 = 100;
    g_sfx_volume = vol_0_100;
}

extern "C" int dsa_platform_get_music_volume(void) { return g_volume; }
extern "C" int dsa_platform_get_sfx_volume(void) { return g_sfx_volume; }

static uint32_t g_voc_dump_n = 0;
static uint8_t *g_voc_raw = NULL;
static uint32_t g_voc_raw_len = 0;
static uint32_t g_voc_raw_cap = 0;

static void write_voc_probe(const int16_t *pcm, uint32_t n, int rate) {
    if (!pcm || n == 0 || rate <= 0 || n <= g_voc_dump_n) return;
    const char *dump = getenv("DSA_DUMP_WAV");
    if (!dump || !dump[0]) return;
    char path[1024];
    snprintf(path, sizeof(path), "%s", dump);
    char *slash = strrchr(path, '\\');
    char *fsl = strrchr(path, '/');
    if (!slash || (fsl && fsl > slash)) slash = fsl;
    if (!slash || (size_t)(slash + 1 - path) + 14 >= sizeof(path)) return;
    memcpy(slash + 1, "voc_probe.wav", 14);
    if (n > (uint32_t)rate * 2u) n = (uint32_t)rate * 2u;
    FILE *fp = fopen(path, "wb");
    if (!fp) return;
    const int data_bytes = (int)n * 2 * (int)sizeof(int16_t);
    uint8_t hdr[44];
    memset(hdr, 0, sizeof(hdr));
    memcpy(hdr, "RIFF", 4);
    uint32_t chunk = 36u + (uint32_t)data_bytes;
    memcpy(hdr + 4, &chunk, 4);
    memcpy(hdr + 8, "WAVEfmt ", 8);
    uint32_t fmt_size = 16;
    memcpy(hdr + 16, &fmt_size, 4);
    uint16_t audio_fmt = 1, ch = 2, bits = 16;
    uint32_t srate = (uint32_t)rate;
    uint32_t byte_rate = srate * 4u;
    uint16_t align = 4;
    memcpy(hdr + 20, &audio_fmt, 2);
    memcpy(hdr + 22, &ch, 2);
    memcpy(hdr + 24, &srate, 4);
    memcpy(hdr + 28, &byte_rate, 4);
    memcpy(hdr + 32, &align, 2);
    memcpy(hdr + 34, &bits, 2);
    memcpy(hdr + 36, "data", 4);
    uint32_t dsz = (uint32_t)data_bytes;
    memcpy(hdr + 40, &dsz, 4);
    fwrite(hdr, 1, 44, fp);
    for (uint32_t i = 0; i < n; ++i) {
        int16_t s = pcm[i];
        fwrite(&s, sizeof(s), 1, fp);
        fwrite(&s, sizeof(s), 1, fp);
    }
    fclose(fp);
    g_voc_dump_n = n;
}

static int voc_decode(const unsigned char *voc_data, uint32_t voc_len,
                      int16_t **out_pcm, uint32_t *out_count, uint32_t *out_rate, int *out_peak) {
    *out_pcm = NULL;
    *out_count = 0;
    if (!voc_data || voc_len < 26) return 0;
    if (memcmp(voc_data, "Creative Voice File\x1a", 20) != 0) return 0;
    uint16_t hdr_size = (uint16_t)voc_data[20] | ((uint16_t)voc_data[21] << 8);
    if (hdr_size < 20 || hdr_size >= voc_len) return 0;
    uint32_t src_rate = 11025;
    int rate_from_type8 = 0;
    uint32_t raw_count = 0;
    uint32_t scan = hdr_size;
    while (scan < voc_len) {
        uint8_t bt = voc_data[scan];
        if (bt == 0 || scan + 4 > voc_len) break;
        uint32_t blen = (uint32_t)voc_data[scan + 1] | ((uint32_t)voc_data[scan + 2] << 8) | ((uint32_t)voc_data[scan + 3] << 16);
        if (scan + 4 + blen > voc_len) blen = voc_len - (scan + 4);
        if (bt == 8 && blen >= 4) {
            uint16_t tc = (uint16_t)voc_data[scan + 4] | ((uint16_t)voc_data[scan + 5] << 8);
            if (tc < 65535) {
                src_rate = 256000000u / (65536u - (uint32_t)tc);
                rate_from_type8 = 1;
            }
        } else if (bt == 1 && blen > 2) {
            if (!rate_from_type8) {
                uint8_t sr_div = voc_data[scan + 4];
                if (sr_div < 255) src_rate = 1000000u / (256u - (uint32_t)sr_div);
            }
            raw_count += blen - 2;
        } else if (bt == 2) {
            raw_count += blen;
        }
        scan += 4 + blen;
    }
    if (raw_count == 0 || src_rate < 1000) return 0;
    uint8_t *raw = (uint8_t *)malloc(raw_count);
    if (!raw) return 0;
    uint32_t wpos = 0;
    scan = hdr_size;
    while (scan < voc_len && wpos < raw_count) {
        uint8_t bt = voc_data[scan];
        if (bt == 0 || scan + 4 > voc_len) break;
        uint32_t blen = (uint32_t)voc_data[scan + 1] | ((uint32_t)voc_data[scan + 2] << 8) | ((uint32_t)voc_data[scan + 3] << 16);
        if (scan + 4 + blen > voc_len) blen = voc_len - (scan + 4);
        if (bt == 1 && blen > 2) {
            uint32_t n = blen - 2;
            if (wpos + n > raw_count) n = raw_count - wpos;
            memcpy(raw + wpos, voc_data + scan + 6, n);
            wpos += n;
        } else if (bt == 2 && blen > 0) {
            uint32_t n = blen;
            if (wpos + n > raw_count) n = raw_count - wpos;
            memcpy(raw + wpos, voc_data + scan + 4, n);
            wpos += n;
        }
        scan += 4 + blen;
    }
    uint32_t dec_rate = g_rate > 0 ? (uint32_t)g_rate : 44100u;
    uint32_t dec_count = (uint32_t)(((uint64_t)wpos * dec_rate) / src_rate);
    if (dec_count == 0) { free(raw); return 0; }
    int16_t *pcm = (int16_t *)malloc(dec_count * sizeof(int16_t));
    if (!pcm) { free(raw); return 0; }
    for (uint32_t i = 0; i < dec_count; ++i) {
        uint32_t src_idx = (uint32_t)(((uint64_t)i * src_rate) / dec_rate);
        if (src_idx >= wpos) src_idx = wpos - 1;
        pcm[i] = (int16_t)(((int)raw[src_idx] - 128) * 256);
    }
    free(raw);
    int peak = 0;
    for (uint32_t i = 0; i < dec_count; ++i) {
        int a = pcm[i] < 0 ? -(int)pcm[i] : (int)pcm[i];
        if (a > peak) peak = a;
    }
    *out_pcm = pcm;
    *out_count = dec_count;
    *out_rate = dec_rate;
    *out_peak = peak;
    return 1;
}

extern "C" int dsa_platform_submit_voc_chunk(const unsigned char *data, uint32_t len) {
    if (!data || len == 0) return 0;
    int fresh = (len >= 26 && memcmp(data, "Creative Voice File\x1a", 20) == 0);
    if (fresh) g_voc_raw_len = 0;
    else if (g_voc_raw_len == 0) return 0;
    if (g_voc_raw_len + len > g_voc_raw_cap) {
        uint32_t cap = g_voc_raw_cap ? g_voc_raw_cap * 2u : 65536u;
        while (cap < g_voc_raw_len + len) cap *= 2u;
        uint8_t *grown = (uint8_t *)realloc(g_voc_raw, cap);
        if (!grown) return 0;
        g_voc_raw = grown;
        g_voc_raw_cap = cap;
    }
    memcpy(g_voc_raw + g_voc_raw_len, data, len);
    g_voc_raw_len += len;
    int16_t *pcm = NULL;
    uint32_t count = 0, rate = 44100;
    int peak = 0;
    if (!voc_decode(g_voc_raw, g_voc_raw_len, &pcm, &count, &rate, &peak)) return 0;
    write_voc_probe(pcm, count, (int)rate);
    char msg[96];
    snprintf(msg, sizeof(msg), "%s samples=%u peak=%d rate=%u",
             fresh ? "voc_ok" : "voc_weiter", count, peak, rate);
    ton_log(msg);
    cd_lock();
    uint32_t keep = fresh ? 0 : g_voc_pos;
    if (g_voc) free(g_voc);
    g_voc = pcm;
    g_voc_len = count;
    g_voc_pos = keep < count ? keep : count;
    if (fresh) g_voc_plays++;
    ensure_wave_locked();
    cd_unlock();
    submit_pending();
    return 1;
}

extern "C" int dsa_platform_play_voc(const unsigned char *voc_data, uint32_t voc_len) {
    g_voc_raw_len = 0;
    return dsa_platform_submit_voc_chunk(voc_data, voc_len);
}

extern "C" int dsa_platform_voc_is_playing(void) {
    cd_lock();
    int active = (g_voc != NULL && g_voc_pos < g_voc_len && g_wave != NULL) ? 1 : 0;
    cd_unlock();
    return active;
}

extern "C" void dsa_platform_stop_voc(void) {
    cd_lock();
    if (g_voc) {
        free(g_voc);
        g_voc = NULL;
    }
    g_voc_len = 0;
    g_voc_pos = 0;
    g_voc_raw_len = 0;
    cd_unlock();
}
#endif /* __EMSCRIPTEN__ */

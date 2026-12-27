#ifndef DSA_COMPAT_IO_H
#define DSA_COMPAT_IO_H

#ifndef __EMSCRIPTEN__
#include_next <io.h>
#else
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>
#include <strings.h>
#include <stdio.h>
#include <stdlib.h>

#ifndef O_BINARY
#define O_BINARY 0
#endif
#ifndef _O_BINARY
#define _O_BINARY 0
#endif
#ifndef _O_RDONLY
#define _O_RDONLY O_RDONLY
#endif
#ifndef _O_WRONLY
#define _O_WRONLY O_WRONLY
#endif
#ifndef _O_RDWR
#define _O_RDWR O_RDWR
#endif
#ifndef _O_CREAT
#define _O_CREAT O_CREAT
#endif
#ifndef _O_TRUNC
#define _O_TRUNC O_TRUNC
#endif
#ifndef _O_APPEND
#define _O_APPEND O_APPEND
#endif
#ifndef S_IREAD
#define S_IREAD 0400
#endif
#ifndef S_IWRITE
#define S_IWRITE 0200
#endif

#ifdef __cplusplus
extern "C" {
#endif

int  _open(const char *path, int oflag, ...);
int  _creat(const char *path, int attr);
int  _read(int fd, void *buf, unsigned int cnt);
int  _write(int fd, const void *buf, unsigned int cnt);
long _lseek(int fd, long offset, int origin);
int  _close(int fd);
long _filelength(int fd);
long filelength(int fd);
long _tell(int fd);
long tell(int fd);
int  _unlink(const char *path);
int  _chdir(const char *path);
int  _mkdir(const char *path);
char *_getcwd(char *buf, size_t size);

#ifdef __cplusplus
}
static inline int mkdir(const char *path) { return _mkdir(path); }
#else
#define mkdir(p) _mkdir(p)
#endif
#endif /* __EMSCRIPTEN__ */

#endif /* DSA_COMPAT_IO_H */

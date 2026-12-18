#ifndef D64_STAGE715_RUNTIME_H
#define D64_STAGE715_RUNTIME_H
#include <stddef.h>
#include <stdint.h>
#ifndef D64_STAGE715_CALL
# ifdef _WIN32
#  define D64_STAGE715_CALL __cdecl
# else
#  define D64_STAGE715_CALL
# endif
#endif
#ifndef D64_STAGE715_STDCALL
# if defined(_WIN32) && !defined(_WIN64)
#  define D64_STAGE715_STDCALL __stdcall
# else
#  define D64_STAGE715_STDCALL D64_STAGE715_CALL
# endif
#endif
#ifdef __cplusplus
extern "C" {
#endif
/* All pointers belong to the calling translation unit. Callbacks use the
 * original allocator, factory and string routines; no CRT ownership crosses
 * a DLL boundary. The descriptor is borrowed only for this call. */
typedef struct DBaseQtExceptionBindings {
    const char **message;
    uint32_t *length;
    char **temporary;
    void **object;
    void **head;
    void *(D64_STAGE715_CALL *allocate)(size_t);
    void (D64_STAGE715_CALL *release)(void *);
    void *(D64_STAGE715_CALL *copy)(void *, const void *, size_t);
    int (D64_STAGE715_STDCALL *lengthOf)(const char *);
    void *(D64_STAGE715_CALL *create0)(void);
    void *(D64_STAGE715_CALL *createOwner)(void *);
    void (D64_STAGE715_CALL *setMessage)(void *, const char *);
    const char *(D64_STAGE715_CALL *getMessage)(void *);
} DBaseQtExceptionBindings;
struct DBaseQtOutputBindings;
D64QT5_API void D64_STAGE715_CALL DBaseQtWriteIndirect(
    const char *const *text, const int *length,
    const struct DBaseQtOutputBindings *state);
D64QT5_API void D64_STAGE715_CALL DBaseQtMakeException(
    const DBaseQtExceptionBindings *state);
#ifdef __cplusplus
}
#endif
#endif

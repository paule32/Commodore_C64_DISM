// ---------------------------------------------------------------------------
// \file windows.cc
// \note Copyright (c) 2026 by Jens Kallup - paule32
//       all rights reserved.
// ---------------------------------------------------------------------------
# include "stddef.h"
# include "windows.h"

// Stage 678: when embedded in the Qt DLL, initialize WinAPI pointers
// from the OS import table rather than overwriting WinAPI entrypoints.
#ifdef D64_QT5_EMBEDDED
#define D64_PFN(symbol) &symbol
#else
#define D64_PFN(symbol) nullptr
#endif

// ---------------------------------------------------------------------------
// Windows error handling ...
// ---------------------------------------------------------------------------
PFN_GetLastError    p_GetLastError    = D64_PFN(GetLastError);
PFN_SetLastError    p_SetLastError    = D64_PFN(SetLastError);

PFN_GetProcAddress  p_GetProcAddress  = D64_PFN(GetProcAddress);
PFN_GetStdHandle    p_GetStdHandle    = D64_PFN(GetStdHandle);
PFN_ExitProcess     p_ExitProcess     = D64_PFN(ExitProcess);

// ---------------------------------------------------------------------------
// Windows command line interface (console) ...
// ---------------------------------------------------------------------------
PFN_GetCommandLineA p_GetCommandLineA = D64_PFN(GetCommandLineA);
PFN_MessageBoxA     p_MessageBoxA     = D64_PFN(MessageBoxA);

// ---------------------------------------------------------------------------
// locales language code identifiers ...
// ---------------------------------------------------------------------------
PFN_GetUserDefaultLCID   p_GetUserDefaultLCID   = D64_PFN(GetUserDefaultLCID);
PFN_GetSystemDefaultLCID p_GetSystemDefaultLCID = D64_PFN(GetSystemDefaultLCID);

PFN_ReadFile        p_ReadFile        = D64_PFN(ReadFile);
PFN_WriteFile       p_WriteFile       = D64_PFN(WriteFile);
// ---------------------------------------------------------------------------
// disk drive proto types ...
// ---------------------------------------------------------------------------
PFN_GetDriveTypeA         p_GetDriveTypeA         = D64_PFN(GetDriveTypeA);

PFN_GetDiskFreeSpaceExA   p_GetDiskFreeSpaceExA   = D64_PFN(GetDiskFreeSpaceExA);
PFN_GetDiskFreeSpaceA     p_GetDiskFreeSpaceA     = D64_PFN(GetDiskFreeSpaceA);

PFN_GetVolumeInformationA p_GetVolumeInformationA = D64_PFN(GetVolumeInformationA);

// ---------------------------------------------------------------------------
// windows network stuff ...
// ---------------------------------------------------------------------------
PFN_WNetGetConnectionA    p_WNetGetConnectionA    = D64_PFN(WNetGetConnectionA);

#ifdef D64_QT5_EMBEDDED
// This pointer is defined in loader.cc for the standalone DLL, but loader.cc
// is intentionally excluded from the Qt5-embedded runtime.
PFN_LoadLibraryA p_LoadLibraryA = D64_PFN(LoadLibraryA);
#endif

#ifdef __cplusplus
extern "C" {
#endif

#ifndef D64_QT5_EMBEDDED
DLL_API HMODULE JIT_STDCALL LoadLibraryA(LPCSTR  lpLibFileName) {
    return p_LoadLibraryA(lpLibFileName);
}

DLL_API int JIT_STDCALL MessageBoxA(
    HANDLE hwnd,
    const char* text,
    const char* caption,
    unsigned int type) {
    return p_MessageBoxA(hwnd, text, caption, type);
}

#endif // !D64_QT5_EMBEDDED
DLL_API VOID
_jit_ExitProcess(DWORD uExitCode) {
    p_ExitProcess(uExitCode);
}
#ifndef D64_QT5_EMBEDDED
DLL_API VOID
ExitProcess(DWORD uExitCode) {
    p_ExitProcess(uExitCode);
}
DLL_API DWORD
GetLastError(void){
    return p_GetLastError();
}

DLL_API VOID
SetLastError(DWORD error) {
    p_SetLastError(error);
}

DLL_API BOOL JIT_STDCALL WriteFile(HANDLE h, const void *b, DWORD l, DWORD *w, void *r) {
    return p_WriteFile(h, b, l, w, r);
}
DLL_API BOOL JIT_STDCALL ReadFile (HANDLE h, const void *b, DWORD l, DWORD *w, void *r) {
    return p_ReadFile (h, b, l, w, r);
}

#endif // !D64_QT5_EMBEDDED
static unsigned int _jit_strlen_local(const char *s)
{
    unsigned int n = 0;
    while (s && s[n])
        n++;
    return n;
}
extern "C" void _jit_print_text(const char *s)
{
    if (!s) return;
    HANDLE h = p_GetStdHandle(STD_OUTPUT_HANDLE);
    if (!h) return;

    DWORD written = 0;
    p_WriteFile(
        h,
        s,
        _jit_strlen_local(s),
        &written,
        0
    );
}

#ifndef D64_QT5_EMBEDDED
DLL_API LPSTR   JIT_STDCALL GetCommandLineA(VOID) {
    return p_GetCommandLineA();
}
DLL_API HANDLE  JIT_STDCALL GetStdHandle(DWORD h) {
    return p_GetStdHandle(h);
}

DLL_API FARPROC JIT_STDCALL GetProcAddress(
    HMODULE hModule,
    LPCSTR lpProcName) {
    return p_GetProcAddress(hModule, lpProcName);
}

DLL_API UINT
GetDriveTypeA(const char *rootPath) {
    return p_GetDriveTypeA(rootPath);
}

DLL_API BOOL
GetDiskFreeSpaceExA(
    LPCSTR          lpDirectoryName,
    PULARGE_INTEGER lpFreeBytesAvailableToCaller,
    PULARGE_INTEGER lpTotalNumberOfBytes,
    PULARGE_INTEGER lpTotalNumberOfFreeBytes) {
    
    return p_GetDiskFreeSpaceExA(
        lpDirectoryName,
        lpFreeBytesAvailableToCaller,
        lpTotalNumberOfBytes,
        lpTotalNumberOfFreeBytes
    );
}

DLL_API BOOL JIT_STDCALL GetDiskFreeSpaceA(
    LPCSTR  lpRootPathName,
    LPDWORD lpSectorsPerCluster,
    LPDWORD lpBytesPerSector,
    LPDWORD lpNumberOfFreeClusters,
    LPDWORD lpTotalNumberOfClusters) {
    
    return p_GetDiskFreeSpaceA(
        lpRootPathName,
        lpSectorsPerCluster,
        lpBytesPerSector,
        lpNumberOfFreeClusters,
        lpTotalNumberOfClusters
    );
}

DLL_API BOOL JIT_STDCALL GetVolumeInformationA(
    LPCSTR  lpRootPathName,
    LPSTR   lpVolumeNameBuffer,
    DWORD   nVolumeNameSize,
    LPDWORD lpVolumeSerialNumber,
    LPDWORD lpMaximumComponentLength,
    LPDWORD lpFileSystemFlags,
    LPSTR   lpFileSystemNameBuffer,
    DWORD   nFileSystemNameSize) {
    
    return p_GetVolumeInformationA(
        lpRootPathName,
        lpVolumeNameBuffer,
        nVolumeNameSize,
        lpVolumeSerialNumber,
        lpMaximumComponentLength,
        lpFileSystemFlags,
        lpFileSystemNameBuffer,
        nFileSystemNameSize
    );
}

DLL_API DWORD JIT_STDCALL WNetGetConnectionA(
    LPCSTR  lpLocalName,
    LPSTR   lpRemoteName,
    LPDWORD lpnLength) {
    
    return p_WNetGetConnectionA(
        lpLocalName,
        lpRemoteName,
        lpnLength
    );
}

#endif // !D64_QT5_EMBEDDED

#ifdef __cplusplus
};
#endif


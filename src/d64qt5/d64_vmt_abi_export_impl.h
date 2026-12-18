#pragma once
// Included once by d64qt5_bridge.cpp, after d64qt5_bridge.h.
#ifdef _WIN32
extern "C" unsigned int __cdecl d64_native_vmt_inherit_abi(void);
extern "C" D64QT5_API unsigned int __cdecl jit_vmt_inherit_abi(void)
{
    return d64_native_vmt_inherit_abi();
}
#endif

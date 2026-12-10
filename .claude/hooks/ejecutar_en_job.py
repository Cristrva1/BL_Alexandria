"""Ejecuta un comando de verificación dentro de un Job Object de Windows."""

import ctypes
from ctypes import wintypes
import subprocess
import sys


class LimitesBasicos(ctypes.Structure):
    _fields_ = [
        ("PerProcessUserTimeLimit", ctypes.c_int64),
        ("PerJobUserTimeLimit", ctypes.c_int64),
        ("LimitFlags", wintypes.DWORD),
        ("MinimumWorkingSetSize", ctypes.c_size_t),
        ("MaximumWorkingSetSize", ctypes.c_size_t),
        ("ActiveProcessLimit", wintypes.DWORD),
        ("Affinity", ctypes.c_size_t),
        ("PriorityClass", wintypes.DWORD),
        ("SchedulingClass", wintypes.DWORD),
    ]


class LimitesExtendidos(ctypes.Structure):
    _fields_ = [
        ("BasicLimitInformation", LimitesBasicos),
        ("IoInfo", ctypes.c_uint64 * 6),
        ("ProcessMemoryLimit", ctypes.c_size_t),
        ("JobMemoryLimit", ctypes.c_size_t),
        ("PeakProcessMemoryUsed", ctypes.c_size_t),
        ("PeakJobMemoryUsed", ctypes.c_size_t),
    ]


def ejecutar(comando):
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    kernel.CreateJobObjectW.restype = wintypes.HANDLE
    kernel.SetInformationJobObject.argtypes = [
        wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD,
    ]
    kernel.SetInformationJobObject.restype = wintypes.BOOL
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    kernel.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    kernel.AssignProcessToJobObject.restype = wintypes.BOOL

    clase_limites_extendidos = 9  # JobObjectExtendedLimitInformation
    terminar_al_cerrar = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    limites = LimitesExtendidos()
    limites.BasicLimitInformation.LimitFlags = terminar_al_cerrar
    job = kernel.CreateJobObjectW(None, None)
    if not job or not kernel.SetInformationJobObject(
        job, clase_limites_extendidos, ctypes.byref(limites), ctypes.sizeof(limites),
    ):
        raise ctypes.WinError(ctypes.get_last_error())
    if not kernel.AssignProcessToJobObject(job, kernel.GetCurrentProcess()):
        raise ctypes.WinError(ctypes.get_last_error())
    # El Job conserva un solo handle en este proceso. Al salir o ser terminado,
    # Windows lo cierra y termina los procesos que el shell haya dejado vivos.
    return subprocess.run(comando, shell=True).returncode


if __name__ == "__main__":
    sys.exit(ejecutar(sys.argv[1]))

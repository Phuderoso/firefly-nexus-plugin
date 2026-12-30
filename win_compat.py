"""Windows stand-in for the POSIX ``fcntl`` module used by firefly-nexus 0.3.4.

The pinned server imports ``fcntl`` while loading the bridge service. Native
Windows has no ``fcntl``, so the plugin entry point installs this module first.
Locking uses ``msvcrt``, which is the same fallback ``local_mcp`` already uses
when ``fcntl`` is missing. A blocking ``flock`` retries until the lock is held;
``msvcrt.LK_LOCK`` alone gives up after about 10 seconds.

Remove this module when the plugin pin moves to firefly-nexus 0.4.0, which
ships ``filelock.py``.
"""

from __future__ import annotations

import errno
import os
import sys
import time

LOCK_SH = 1
LOCK_EX = 2
LOCK_NB = 4
LOCK_UN = 8


def _fileno(fd: int | object) -> int:
    if hasattr(fd, "fileno"):
        return int(fd.fileno())  # type: ignore[union-attr]
    return int(fd)  # type: ignore[arg-type]


def _ensure_lock_byte(fd: int) -> None:
    if os.fstat(fd).st_size == 0:
        os.write(fd, b"\0")
    os.lseek(fd, 0, os.SEEK_SET)


def flock(fd: int | object, operation: int) -> None:
    import msvcrt

    handle = _fileno(fd)
    nonblock = bool(operation & LOCK_NB)
    op = operation & ~LOCK_NB
    if op == LOCK_UN:
        os.lseek(handle, 0, os.SEEK_SET)
        try:
            msvcrt.locking(handle, msvcrt.LK_UNLCK, 1)
        except OSError:
            return
        return
    _ensure_lock_byte(handle)
    if op == LOCK_SH:
        mode = msvcrt.LK_NBRLCK if nonblock else msvcrt.LK_RLCK
    elif op == LOCK_EX:
        mode = msvcrt.LK_NBLCK if nonblock else msvcrt.LK_LOCK
    else:
        raise OSError(errno.EINVAL, "invalid flock operation")
    while True:
        try:
            msvcrt.locking(handle, mode, 1)
            return
        except OSError as exc:
            if nonblock:
                raise BlockingIOError(errno.EAGAIN, "lock is held") from exc
            time.sleep(0.05)


def install() -> None:
    if sys.platform != "win32":
        return
    if "fcntl" not in sys.modules:
        sys.modules["fcntl"] = sys.modules[__name__]

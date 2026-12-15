"""Entry point dell'applicazione CUDA Core Monitor.

Installa prima di tutto un hook di crash: se il processo muore durante
l'avvio (import falliti, DLL Qt non caricabili, ecc.) il traceback viene
scritto in ``crash.log`` nella cartella log invece di sparire in
silenzio (l'eseguibile Nuitka non ha una console propria).
"""
import faulthandler
import sys
import tempfile
import traceback
from pathlib import Path

from logger import LOG_DIR


def _crash_file() -> Path:
    """Path scrivibile del crash log (fallback: directory temporanea)."""
    try:
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        return LOG_DIR / "crash.log"
    except OSError:
        return Path(tempfile.gettempdir()) / "cuda_core_monitor_crash.log"


_crash = None
try:
    _crash = open(_crash_file(), "a", encoding="utf-8")
    faulthandler.enable(_crash)
except OSError:
    pass


def _excepthook(exc_type, exc, tb):
    """Scrive le eccezioni non gestite nel crash log."""
    if _crash is not None:
        traceback.print_exception(exc_type, exc, tb, file=_crash)
        _crash.flush()
    if sys.stderr is not None:
        sys.__excepthook__(exc_type, exc, tb)


sys.excepthook = _excepthook

from cuda_core_monitor import main  # noqa: E402

if __name__ == "__main__":
    main()

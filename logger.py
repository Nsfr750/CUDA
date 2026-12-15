"""Sistema di logging dell'applicazione.

Scrive su file rotante nella cartella dati utente
(``%LOCALAPPDATA%\\Tuxxle\\CUDA Core Monitor\\logs`` su Windows,
``~/.local/state/cuda-core-monitor/logs`` altrove) e mostra solo i
warning (e superiori) sulla console.
"""
import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from version import APP_NAME


def _default_log_dir() -> Path:
    """Directory log per-utente, sempre scrivibile.

    La build standalone/onefile non può scrivere accanto all'eseguibile
    (es. se installato in ``Program Files``): si usa la cartella dati
    utente del sistema operativo.
    """
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA")
                    or Path.home() / "AppData" / "Local")
        return base / "Tuxxle" / APP_NAME / "logs"
    base = Path(os.environ.get("XDG_STATE_HOME")
                or Path.home() / ".local" / "state")
    return base / "cuda-core-monitor" / "logs"


LOG_DIR = _default_log_dir()
# Sovrascrivibile via env (es. i test usano logs/tests.log)
LOG_FILE = Path(os.environ.get(
    "CUDA_MONITOR_LOG", LOG_DIR / "cuda_core_monitor.log"))
_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
_ROOT_NAME = "cuda_core_monitor"

def _configure_root() -> logging.Logger:
    """Configura il logger radice dell'applicazione (una sola volta)."""
    root = logging.getLogger(_ROOT_NAME)
    if root.handlers:
        return root
    root.setLevel(logging.DEBUG)
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        fh = RotatingFileHandler(LOG_FILE, maxBytes=1_000_000,
                                 backupCount=3, encoding="utf-8")
        fh.setFormatter(logging.Formatter(_FORMAT))
        root.addHandler(fh)
    except OSError:
        pass  # posizione non scrivibile: resta solo l'handler console

    ch = logging.StreamHandler()
    ch.setLevel(logging.WARNING)
    ch.setFormatter(logging.Formatter(_FORMAT))
    root.addHandler(ch)
    return root


def get_logger(name: str = "") -> logging.Logger:
    """Restituisce un logger figlio di ``cuda_core_monitor``.

    Args:
        name: nome del modulo chiamante (usare ``__name__``).

    Returns:
        Un ``logging.Logger`` che propaga gli handler al logger radice.
    """
    root = _configure_root()
    if not name or name == _ROOT_NAME:
        return root
    return logging.getLogger(f"{_ROOT_NAME}.{name}")

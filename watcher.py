"""
Monitoramento em tempo real da pasta de downloads via watchdog.
"""

import os
import time
import logging

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from config import (
    DOWNLOADS_PATH,
    IGNORED_EXTENSIONS,
    STABLE_CHECK_INTERVAL,
    STABLE_CHECK_RETRIES,
    LOG_FILE,
)
from organizer import move_file, organize_existing_files

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("watcher")


def is_ignored(filepath: str) -> bool:
    ext = os.path.splitext(filepath)[1].lower()
    return ext in IGNORED_EXTENSIONS


def wait_until_stable(filepath: str) -> bool:
    """Aguarda o arquivo parar de crescer antes de mover.
    Evita mover um download que ainda está em progresso.
    ATENÇÃO: isso bloqueia a thread do observer enquanto espera —
    aceitável para uso pessoal, não escala para alta concorrência de eventos."""
    last_size = -1
    stable_count = 0

    while stable_count < STABLE_CHECK_RETRIES:
        if not os.path.exists(filepath):
            return False
        try:
            current_size = os.path.getsize(filepath)
        except OSError:
            return False

        if current_size == last_size:
            stable_count += 1
        else:
            stable_count = 0
            last_size = current_size

        time.sleep(STABLE_CHECK_INTERVAL)

    return True


class DownloadsHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        self._process(event.src_path)

    def on_moved(self, event):
        # Cobre o caso comum do Chrome: arquivo.crdownload -> arquivo.ext
        if event.is_directory:
            return
        self._process(event.dest_path)

    def _process(self, filepath: str) -> None:
        if is_ignored(filepath):
            log.debug(f"Ignorado (download em progresso): {filepath}")
            return

        if wait_until_stable(filepath):
            move_file(filepath)


def main() -> None:
    if not os.path.isdir(DOWNLOADS_PATH):
        log.error(f"Pasta de monitoramento não existe: {DOWNLOADS_PATH}")
        return

    log.info(f"Organizando arquivos já existentes em {DOWNLOADS_PATH}...")
    moved = organize_existing_files()
    log.info(f"{moved} arquivo(s) organizado(s) na varredura inicial.")

    event_handler = DownloadsHandler()
    observer = Observer()
    observer.schedule(event_handler, DOWNLOADS_PATH, recursive=False)
    observer.start()
    log.info(f"Monitorando: {DOWNLOADS_PATH}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        log.info("Encerrado pelo usuário.")
    observer.join()


if __name__ == "__main__":
    main()

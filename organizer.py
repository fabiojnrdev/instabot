"""
Regras de classificação e movimentação de arquivos.
Sem dependência de watchdog aqui — isso é testável isoladamente.
"""

import os
import shutil
import logging
from typing import Optional

from config import EXTENSION_MAP, OUTROS_FOLDER, DOWNLOADS_PATH

log = logging.getLogger("organizer")


def get_category(filename: str) -> str:
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return category
    return OUTROS_FOLDER


def resolve_conflict(dest_path: str) -> str:
    """Se o destino já existe, anexa sufixo numérico. Nunca sobrescreve."""
    if not os.path.exists(dest_path):
        return dest_path

    base, ext = os.path.splitext(dest_path)
    counter = 1
    new_path = f"{base}_{counter}{ext}"
    while os.path.exists(new_path):
        counter += 1
        new_path = f"{base}_{counter}{ext}"
    return new_path


def move_file(filepath: str) -> Optional[str]:
    """Move um arquivo para a subpasta correspondente à sua categoria.
    Retorna o caminho final ou None em caso de falha."""
    if not os.path.isfile(filepath):
        log.warning(f"Ignorado (não é arquivo ou já foi movido): {filepath}")
        return None

    filename = os.path.basename(filepath)

    # Nunca mover o próprio log ou arquivos ocultos do sistema
    if filename.startswith("."):
        return None

    category = get_category(filename)
    dest_folder = os.path.join(DOWNLOADS_PATH, category)

    try:
        os.makedirs(dest_folder, exist_ok=True)
    except OSError as e:
        log.error(f"Não foi possível criar pasta {dest_folder}: {e}")
        return None

    dest_path = resolve_conflict(os.path.join(dest_folder, filename))

    try:
        shutil.move(filepath, dest_path)
        log.info(f"Movido: {filename} -> {category}/")
        return dest_path
    except (PermissionError, OSError) as e:
        log.error(f"Falha ao mover {filename}: {e}")
        return None


def organize_existing_files() -> int:
    """Varre a pasta monitorada e organiza arquivos já presentes nela.
    Retorna a quantidade de arquivos movidos."""
    if not os.path.isdir(DOWNLOADS_PATH):
        log.error(f"Pasta não encontrada: {DOWNLOADS_PATH}")
        return 0

    moved = 0
    for entry in os.listdir(DOWNLOADS_PATH):
        full_path = os.path.join(DOWNLOADS_PATH, entry)
        if os.path.isfile(full_path) and move_file(full_path):
            moved += 1
    return moved

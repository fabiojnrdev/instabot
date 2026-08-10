"""
Configuração central do organizador de downloads.
Nada de lógica aqui — só constantes.
"""

import os

# Pasta monitorada. Pode ser sobrescrita via variável de ambiente DOWNLOADS_PATH.
DOWNLOADS_PATH = os.path.expanduser(os.getenv("DOWNLOADS_PATH", "~/Downloads"))

# Categoria -> lista de extensões (minúsculas, com ponto)
EXTENSION_MAP = {
    "Imagens":      [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documentos":   [".pdf", ".doc", ".docx", ".txt", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
    "Compactados":  [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Instaladores": [".exe", ".msi", ".dmg", ".deb", ".appimage"],
    "Audio":        [".mp3", ".wav", ".flac", ".ogg", ".m4a"],
    "Video":        [".mp4", ".mkv", ".avi", ".mov", ".webm"],
    "Codigo":       [".py", ".js", ".ts", ".java", ".c", ".cpp", ".json", ".html", ".css", ".sh"],
}

# Extensões que indicam download incompleto — nunca processar
IGNORED_EXTENSIONS = {".crdownload", ".part", ".tmp", ".download"}

# Categoria padrão para extensões não mapeadas
OUTROS_FOLDER = "Outros"

# Espera por estabilidade de tamanho antes de mover (evita pegar arquivo pela metade)
STABLE_CHECK_INTERVAL = 1.0   # segundos entre checagens
STABLE_CHECK_RETRIES = 3      # nº de leituras iguais consecutivas para considerar estável

LOG_FILE = "organizer.log"

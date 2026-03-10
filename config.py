import os
from dotenv import load_dotenv

load_dotenv()

def get_env(name: str, default=None, cast=str):
    value = os.getenv(name, default)
    if cast and value is not None:
        try:
            return cast(value)
        except Exception:
            return value
    return value


LOG_PATH = get_env("LOG_PATH", "./LOGS")

def build_log_path(filename: str):
    # If absolute path, do not modify
    if filename.startswith("/"):
        return filename
    return os.path.join(LOG_PATH, filename)


CONFIG = {
    "alloy": {
        "name": "Alloy",
        "bin": get_env("ALLOY_BIN"),
        "config": get_env("ALLOY_CONFIG"),
        "log_file": build_log_path(get_env("ALLOY_LOG", "alloy.log")),
        "port": get_env("ALLOY_PORT", 12345, int),
        "description": get_env("ALLOY_DESCRIPTION", "Grafana Alloy collector"),
    },
    "loki": {
        "name": "Loki",
        "bin": get_env("LOKI_BIN"),
        "config": get_env("LOKI_CONFIG"),
        "log_file": build_log_path(get_env("LOKI_LOG", "loki.log")),
        "port": get_env("LOKI_PORT", 3100, int),
        "description": get_env("LOKI_DESCRIPTION", "Grafana Loki storage"),
    },
}


PROCESSES = {
    "alloy": {"process": None, "start_time": None, "log_file": None},
    "loki": {"process": None, "start_time": None, "log_file": None},
}
# config.py (add near LOG_PATH)
TOKEN_SECRET = get_env("TOKEN_SECRET", "DEFAULT_SECRET_KEY")
TOKEN_EXPIRY_DAYS = get_env("TOKEN_EXPIRY_DAYS", 7, int)


def validate_config():
    missing = []
    for app, cfg in CONFIG.items():
        for key, value in cfg.items():
            if value is None:
                missing.append(f"{app.upper()}_{key.upper()}")
    if missing:
        raise RuntimeError("Missing environment variables:\n" + "\n".join(missing))

# src/utils.py
from pathlib import Path
import os, yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")  # lee APP_MSSQL_ODBC y MLFLOW_TRACKING_URI si la pones

def load_conf(conf_path: str | Path):
    """Carga archivo de configuración YAML de la cartera."""
    conf_file = Path(conf_path)
    if not conf_file.exists():
        raise FileNotFoundError(f"No se encontró archivo de configuración: {conf_file}")
    
    raw = conf_file.read_text(encoding="utf-8")
    return yaml.safe_load(os.path.expandvars(raw))

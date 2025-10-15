import os
import time
from datetime import datetime
from pathlib import Path
import argparse
import papermill as pm  # pip install papermill

# === Configuración ===
INTERVAL_MINUTES = 5
NOTEBOOKS = [
    "01_ingesta.ipynb",
    "02_preparacion.ipynb",
    "03_entrenamiento.ipynb",
    "04_Scoring_v2.ipynb",
]

BASE_DIR = Path(__file__).resolve().parent
NB_DIR = BASE_DIR / "notebooks"
OUT_DIR = NB_DIR / "executed"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def run_notebook(nb_name: str, params: dict | None = None, cartera: str = None) -> bool:
    """Ejecuta un notebook con papermill y devuelve True si terminó OK."""
    src = NB_DIR / cartera / nb_name   # notebooks organizados por cartera
    if not src.exists():
        print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] ❌ No encontrado: {src}")
        return False

    dst = OUT_DIR / f"{cartera}__{src.stem}__{datetime.now():%Y%m%d_%H%M%S}.ipynb"
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] ▶ Ejecutando {src.name}")

    try:
        print(f"🔧 Parámetros enviados a {nb_name}: {params}")   # 👈 debug
        pm.execute_notebook(
            input_path=str(src),
            output_path=str(dst),
            parameters=params or {},
            cwd=str(NB_DIR / cartera),  # se ejecuta desde la carpeta de la cartera
            kernel_name=None
        )
        print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] ✅ OK: {src.name} → {dst.name}")
        return True
    except Exception as e:
        print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] ❗ Error en {src.name}: {e}")
        return False



def countdown(seconds: int):
    """Muestra un contador regresivo simple."""
    while seconds > 0:
        mins, secs = divmod(seconds, 60)
        print(f"\rPróxima ejecución en {mins:02d}:{secs:02d}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\rPróxima ejecución en 00:00")


if __name__ == "__main__":
    # Argumentos CLI
    parser = argparse.ArgumentParser()
    parser.add_argument("--cartera", required=True, help="Nombre de la cartera (ej: mibanco_activa, mibanco_castigo)")
    args = parser.parse_args()
    cartera = args.cartera

    print("== Orquestador MLOps (papermill) ==")
    print(f"Cartera seleccionada: {cartera}")
    print(f"Intervalo configurado: {INTERVAL_MINUTES} min\n")

    while True:
        ciclo_ok = True

        # 🚀 Pasamos cartera y conf_path a los notebooks
        params = {
            "cartera": cartera,
            "conf_path": str(BASE_DIR / "conf" / f"{cartera}.yaml")
        }

        for nb in NOTEBOOKS:
            ok = run_notebook(nb, params=params, cartera=cartera)
            ciclo_ok = ciclo_ok and ok

        estado = "OK" if ciclo_ok else "con ERRORES"
        print(f"\n[{datetime.now():%Y-%m-%d %H:%M:%S}] Ciclo completo: {estado}\n")

        wait_seconds = int(INTERVAL_MINUTES * 60)
        countdown(wait_seconds)

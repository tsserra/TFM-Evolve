from pathlib import Path
import subprocess
import tempfile
import shutil

# URL del repositorio de GitHub que contiene los datos de StatsBomb
URL = "https://github.com/hudl/open-data.git"
# Directorio raíz del proyecto y ruta de destino de los datos descargados
ROOT = Path(__file__).resolve().parents[2]
# Ruta de destino de los datos descargados
DESTINATION = ROOT / "data" / "bronze" / "statsbomb"



def download_statsbomb():
    print(f"Downloading StatsBomb data from {URL} to {DESTINATION}")

    DESTINATION.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:

        repository = Path(tmp) / "open-data"
        print("Downloading StatsBomb data...")

        # Clonar el repositorio en el directorio temporal con profundidad 1 para no descargar todo el historial
        subprocess.run(["git", "clone","--depth", "1", URL, str(repository)], check=True)

        # Copiar el contenido del repositorio al directorio de destino
        shutil.copytree(repository / "data", DESTINATION, dirs_exist_ok=True)

        # Obtener el hash del commit del repositorio de origen para registrar la versión de los datos
        commit = subprocess.check_output(
            ["git", "-C", str(repository), "rev-parse", "HEAD"],
            text=True
        ).strip()

        # Guardar el hash del commit en un archivo del directorio de destino
        (DESTINATION / "_source_commit.txt").write_text(commit, encoding="utf-8")

    # Contar los archivos descargados y mostrar el resultado
    total = sum(1 for _ in DESTINATION.rglob("*.json"))

    # Mostrar el resumen de la descarga
    print("Download completed.")
    print(f"JSON files: {total}")
    print(f"Source commit: {commit}")
    print(f"Destination: {DESTINATION}")

if __name__ == "__main__":
    download_statsbomb()
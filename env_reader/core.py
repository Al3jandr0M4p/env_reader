from pathlib import Path
import os

def load_env(filepath: str = ".env", override: bool = False) -> dict:
    """
    Carga variables de entorno desde un archivo .env
    Retorn un diccionario con las variables cargadas.

    Ejemplo .env:
        DB_HOST=localhost
        DB_USER=root
    """

    env = {}
    path = Path(filepath)

    if not path.exists():
        raise FileNotFoundError(f"El archivo {filepath} no encontrado.")
    
    with open(path, "r", encoding="utf=8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue

            key, value = line.split("=", 1)
            key, value = key.strip(), value.strip()

            if (value.startswith('"') and value.endswith('"')) or \
                (value.startswith("'") and value.endswith("'")):
                value = value[1:-1]

            env[key] = value

            if override or key not in os.environ:
                os.environ[key] = value
    
    return env

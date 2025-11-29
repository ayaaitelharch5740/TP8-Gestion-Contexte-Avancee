from contextlib import contextmanager
from pathlib import Path

@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w")
    print(f"[LOG] Fichier {path} ouvert")
    try:
        yield f  
    finally:
        f.close()
        print(f"[LOG] Fichier {path} ferme")
        path.unlink()
        print(f"[LOG] Fichier {path} supprime")


with temp_file() as f:
    f.write("Autre test\n")

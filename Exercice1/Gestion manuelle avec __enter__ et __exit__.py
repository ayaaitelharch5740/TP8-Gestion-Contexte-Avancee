from pathlib import Path

class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w")
        print(f"[LOG] Fichier {self.filepath} ouvert")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        print(f"[LOG] Fichier {self.filepath} ferme")
        self.filepath.unlink()
        print(f"[LOG] Fichier {self.filepath} supprime")
        if exc_type:
            print(f"[ERROR] Exception {exc_type}: {exc_val}")
        
        return False


with TempFileWriter() as f:
    f.write("Contenu temporaire\n")

import csv
from datetime import datetime

class BatchProcessor:
    def __init__(self, csv_file, log_file="journal.log"):
        self.csv_file = csv_file
        self.log_file = log_file
        self.csv_handle = None
        self.log_handle = None

    def __enter__(self):
        try:
            self.csv_handle = open(self.csv_file, newline='', encoding='utf-8')
        except FileNotFoundError:
            raise FileNotFoundError(f"Le fichier CSV '{self.csv_file}' est introuvable.")
        except Exception as e:
            raise Exception(f"Erreur lors de l'ouverture du fichier CSV : {e}")

        try:
            self.log_handle = open(self.log_file, "a", encoding='utf-8')
        except Exception as e:
            if self.csv_handle:
                self.csv_handle.close()
            raise Exception(f"Erreur lors de l'ouverture du fichier journal : {e}")

        # Journalisation du début
        self._log(f"Debut du traitement du fichier '{self.csv_file}'")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self._log(f"Erreur survenue : {exc_val}")
        self._log(f"Fin du traitement du fichier '{self.csv_file}'")
        if self.csv_handle:
            self.csv_handle.close()
        if self.log_handle:
            self.log_handle.close()
        # Ne pas réélever l'exception pour qu'elle soit visible en dehors
        return False

    def _log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_handle.write(f"[{timestamp}] {message}\n")

    def process(self, operation_function=None):
        """
        Traite chaque ligne du CSV. 
        operation_function : fonction appliquee à chaque ligne (optionnelle)
        """
        reader = csv.reader(self.csv_handle)
        for i, row in enumerate(reader, start=1):
            try:
                # Simulation de traitement
                if operation_function:
                    result = operation_function(row)
                else:
                    result = f"Ligne {i} : {row}"
                print(result)
            except Exception as e:
                self._log(f"Erreur lors du traitement de la ligne {i} : {e}")

def transformer_ligne(row):
    
    return " - ".join(row)

with BatchProcessor("C:\PYTHON\TP8\Exercice3\operations.csv") as batch:
    batch.process(transformer_ligne)

from contextlib import ExitStack
from datetime import datetime
from ConnectionManager import ConnectionManager

with ExitStack() as stack:
    # Ouverture du fichier de logs
    log = stack.enter_context(open("log.txt", "a"))
    # Ouverture de la connexion
    conn = stack.enter_context(ConnectionManager("Serveur X"))
    
    # Écriture dans le log
    log.write(f"[{datetime.now()}] Tache effectuee sur {conn.service_name}\n")
    print("[LOG] Tache enregistree dans le fichier log")

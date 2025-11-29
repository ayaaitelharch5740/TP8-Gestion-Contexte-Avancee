from contextlib import ExitStack
from datetime import datetime
from ConnectionManager import ConnectionManager

try:
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a"))
        conn = stack.enter_context(ConnectionManager("Base Y"))
        
        # Simulation d’erreur
        raise RuntimeError("Erreur de traitement")
except RuntimeError as e:
    print(f"[EXCEPTION CAPTUREE] {e}")

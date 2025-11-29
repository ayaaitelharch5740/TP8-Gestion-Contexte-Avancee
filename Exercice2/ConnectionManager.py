from datetime import datetime

class ConnectionManager:
    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        print(f"[{datetime.now()}] Connexion a  {self.service_name} etablie.")
        return self  

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"[{datetime.now()}] Deconnexion de {self.service_name}.")
        if exc_type:
            print(f"[ERROR] Exception detectee : {exc_type.__name__} — {exc_value}")
       
        return False

from httpx import Timeout

# Variable global para almacenar la conexión
mod_model_groq = None

DEFAULT_CONNECT_TIMEOUT = 5.0   # Grok default connection timeout
DEFAULT_TIMEOUT = 60.0          # Grok default timeout.
TIMEOUT = Timeout(timeout=DEFAULT_TIMEOUT, connect=DEFAULT_CONNECT_TIMEOUT)

def set_client(client):
    """
    Establece el cliente global de groq.
    """
    global mod_model_groq
    mod_model_groq = client

def get_client():
    """
    Obtiene el cliente global de groq.
    """
    global mod_model_groq
    return mod_model_groq
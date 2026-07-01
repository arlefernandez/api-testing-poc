 # Fixtures de pytest: arman y entregan los objetos listos 
import pytest
from playwright.sync_api import sync_playwright
from config.settings import BASE_URL
from api_clients.consent_client import ConsentClient

@pytest.fixture(scope="session") # Esto significa que el fixture se ejecuta una sola vez por sesión de pruebas. 
# El @pytest.fixture es un decorador que indica que la función que sigue es un fixture de pytest.
def playwright_instance():
    """Se inicia una instancia de Playwright y se entrega al test."""
    with sync_playwright() as playwright:
# yield es una palabra clave de Python que permite que la función devuelva un valor y luego se reanude desde donde se quedó cuando se llama de nuevo. 
# En este caso, se entrega la instancia de Playwright al test.
        yield playwright
        
@pytest.fixture(scope="session")
def api_request_context(playwright_instance):
    """Se crea un contexto de request para hacer llamadas a la API."""
    # Acá se crea EL APIRequestContext real, usando la BASE_URL de config/settings.py
    context = playwright_instance.request.new_context(base_url=BASE_URL) # context es un objeto que permite hacer requests a la API, usando la URL base definida en settings.py
    yield context
    context.dispose() # Se cierra el contexto de request al finalizar la sesión de pruebas.

@pytest.fixture
def consent_client(api_request_context):
    """Se crea un cliente de API para el endpoint de consent."""
    # ACÁ pasa la magia que venimos hablando:
    # Acá se crea un objeto ConsentClient, que es una clase que hereda de BaseClient
    # y tiene métodos específicos para el endpoint de consent.
    # se crea una INSTANCIA real de ConsentClient.
    # En este momento se ejecuta __init__, y "self" pasa a ser
    # ESTE objeto puntual que se está creando ahora.
    client = ConsentClient(api_request_context)
    yield client 
    client.request_context.dispose() # Se cierra el contexto de request al finalizar el test.

from playwright.sync_api import APIRequestContext

class BaseClient: # clase base para todos los clientes de API
    def __init__(self, request_context: APIRequestContext):
        self.request_context = request_context
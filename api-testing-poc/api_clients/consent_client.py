from api_clients.base_client import BaseClient

class ConsentClient(BaseClient):
    def get_consent_status(self, correlationId: str):
        """Consulta el estado del consentimiento usando el correlationId proporcionado."""
        path ="/api/v1/consent-status"
        params = {"correlationId": correlationId}
        return self.request_context.get(path, params=params)
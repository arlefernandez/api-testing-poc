import pytest
from pytest_bdd import scenarios, given, when, then
from api_clients.consent_client import ConsentClient

scenarios("../../features/consent/consent_status.feature")

@pytest.fixture
def context():
    """Fixture para almacenar el contexto de la prueba."""
    return {}

@given("que la API de consent está disponible")
def api_disponible():
    """Verifica que la API de consent esté disponible."""
    pass

@when('se consulta el estado del consentimiento con correlationId "247b5eac-3arl-4acb-b73f-854b2037d7c3"')
def consultar_consent_status(consent_client,context):
    """Consulta el estado del consentimiento usando el correlationId proporcionado"""
    response = consent_client.get_consent_status(correlationId="247b5eac-3arl-4acb-b73f-854b2037d7c3")  # Reemplaza "abc-123" con un ID de usuario válido
    context["response"] = response

@then("la respuesta debe tener status HTTP 200")
def verificar_status(context):
    assert context["response"].status == 200

@then('el campo "status" del body debe ser "Success"')
def verificar_status_body(context):
    body = context["response"].json()
    assert body["status"] == "Success"

@then('el body debe contener el campo "redirectUrl"')
def verificar_campo_redirect(context):
    body = context["response"].json()
    assert "redirectUrl" in body

@then('el campo "redirectUrl" debe ser una URL válida')
def verificar_valor_redirect(context):
    body = context["response"].json()
    assert body["redirectUrl"].startswith("https://")
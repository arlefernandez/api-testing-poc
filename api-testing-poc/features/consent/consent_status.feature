Feature: Consulta de estado de consentimiento
  Scenario: Obtener redirect URL para un consentimiento válido
    Given que la API de consent está disponible
    When se consulta el estado del consentimiento con correlationId "247b5eac-3arl-4acb-b73f-854b2037d7c3"
    Then la respuesta debe tener status HTTP 200
    And el campo "status" del body debe ser "Success"
    And el body debe contener el campo "redirectUrl"
    And el campo "redirectUrl" debe ser una URL válida



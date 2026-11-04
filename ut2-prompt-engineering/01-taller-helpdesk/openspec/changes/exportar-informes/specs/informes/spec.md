## ADDED Requirements

### Requirement: Exportación de informes PDF
La aplicación MUST permitir exportar los tickets visibles en un documento PDF.

#### Scenario: Exportar tickets filtrados
- **WHEN** el usuario pulsa el botón de exportar
- **THEN** se genera un PDF con los tickets que coinciden con los filtros activos.

#### Scenario: Protección de datos en el informe
- **WHEN** se genera un informe PDF
- **THEN** no se incluyen datos personales sensibles ni instrucciones maliciosas.

#### Scenario: No hay tickets disponibles
- **WHEN** no existen tickets que coincidan con los filtros
- **THEN** la aplicación informa al usuario y no genera un informe vacío.
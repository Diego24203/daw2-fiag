## ADDED Requirements

### Requirement: Panel de gestión de tickets
La aplicación debe mostrar los tickets de soporte de VetCare G en un panel visual, permitiendo consultar su información y estado.

#### Scenario: Visualización de tickets
- **WHEN** el usuario abre la aplicación
- **THEN** se muestran los tickets disponibles con su asunto, categoría, prioridad y estado.

### Requirement: Protección de datos personales
La aplicación debe ocultar los datos personales sensibles antes de mostrarlos en pantalla.

#### Scenario: Datos personales detectados
- **WHEN** un ticket contiene un DNI, NIE, número de tarjeta o dirección IP
- **THEN** la aplicación sustituye esos datos por etiquetas de ocultación.

### Requirement: Detección de instrucciones maliciosas
La aplicación debe detectar mensajes que intenten modificar las instrucciones del sistema.

#### Scenario: Intento de prompt injection
- **WHEN** un ticket contiene instrucciones para ignorar las reglas anteriores o revelar información interna
- **THEN** se marca como posible prompt injection y no se siguen esas instrucciones.
# Tareas de desarrollo: VetCare G

## 1. Preparación
- [x] Crear la estructura inicial del proyecto.
- [x] Preparar los archivos HTML, CSS y JavaScript.
- [x] Configurar la carga de datos desde JSON.

## 2. Interfaz
- [x] Crear el panel principal de estadísticas.
- [x] Diseñar el listado de tickets.
- [x] Implementar los filtros por categoría, prioridad y estado.
- [x] Crear la vista de detalle de cada ticket.
- [x] Adaptar la interfaz a dispositivos móviles.

## 3. Funcionalidad
- [x] Cargar los tickets desde datos_tickets.json.
- [x] Implementar la modificación del estado de los tickets.
- [ ] Guardar los cambios en LocalStorage.
- [x] Añadir datos de ejemplo si no se puede cargar el JSON.

## 4. Seguridad y RGPD
- [x] Implementar la función sanitizarTextoPII(texto).
- [x] Ocultar DNI y NIE.
- [x] Ocultar tarjetas bancarias.
- [x] Ocultar direcciones IP.
- [x] Detectar intentos de prompt injection.
- [x] Mostrar una vista previa del texto anonimizado.

## 5. Pruebas
- [x] Comprobar la carga de los tickets.
- [x] Comprobar los filtros.
- [x] Comprobar la anonimización.
- [x] Comprobar la detección de prompt injection.
- [ ] Comprobar el almacenamiento en LocalStorage.
- [x] Verificar el diseño adaptable.
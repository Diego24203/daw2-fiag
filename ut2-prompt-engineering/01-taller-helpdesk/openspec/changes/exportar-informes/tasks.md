# Tareas: Exportación de informes PDF

## 1. Análisis
- [x] Revisar `proposal.md` y `specs/informes/spec.md`.
- [x] Revisar la estructura actual de `index.html` y `app.js`.
- [x] Identificar los filtros y la búsqueda que determinan los tickets visibles.

## 2. Interfaz
- [x] Añadir el botón visible «Exportar informe PDF».
- [x] Mantener el estilo y la identidad visual de VetCare G.
- [x] Añadir una zona accesible de avisos para exportaciones correctas o sin resultados.

## 3. Generación del PDF
- [x] Exportar únicamente los tickets que coinciden con los filtros y la búsqueda activos.
- [x] Incluir asunto, categoría, prioridad y estado de cada ticket.
- [x] Generar el PDF en local, sin enviar datos a servicios externos.
- [x] Añadir cabecera, resumen de filtros, paginación y pie con la identidad de VetCare G.

## 4. Protección de datos
- [x] Sanear los campos exportados con la función RGPD existente.
- [x] Excluir los tickets identificados como posible prompt injection.
- [x] No incluir descripciones, DNI, NIE, tarjetas, teléfonos, direcciones, matrículas, IBAN, contraseñas ni otros datos personales.
- [x] No modificar la lógica de protección RGPD existente.

## 5. Casos límite
- [x] Mostrar un aviso y no generar PDF cuando no hay tickets válidos para exportar.
- [x] Informar de cuántos tickets se han excluido por posible prompt injection.

## 6. Verificación
- [x] Validar la sintaxis de `app.js` con `node --check`.
- [x] Probar la generación del PDF con un script automatizado y comprobar la presencia de los campos requeridos.
- [x] Comprobar que los datos sensibles de prueba quedan ocultos en el texto saneado.
- [x] Actualizar este archivo de tareas con el estado real.

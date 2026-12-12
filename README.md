# ReembolsaYa · Prototipos funcionales

Prototipos navegables de **ReembolsaYa**, la solución propuesta para la gestión de reembolsos de salud de la EPS ficticia **Nexo Salud EPS**.

Trabajo Final del curso **Métodos Ágiles (1FIS0287)** · UPC · Grupo 01 · Prof. Dadir Ruiz · Lima, diciembre de 2026.

## Prototipos

| N.º | Prototipo | Release | Autor |
|---|---|---|---|
| 1 | Ingreso seguro y validación en SUNAT (incluye cierre de sesión por inactividad) | R1 (MVP) | Danilo Gallardo Alcántara |
| 2 | Requisitos por tipo de atención y registro | R1 (MVP) | Ernesto Arbulú Chumbipuma |
| 3 | Semáforo de documentos | R1 (MVP) | Segundo Vicente Carrasco Castro |
| 4 | Seguimiento, avisos y subsanación | R1 (MVP) | Luz Vanessa Goicochea Chumbe |
| 5 | Simulador del monto a reembolsar | R1 (MVP) | Cristopher Villarroel Andia |
| 6 | Bandeja prevalidada del analista | R1 y R2 | Lorena Nikol Benites Cubas |

## Cómo verlos

- **En línea:** abrir la página publicada con GitHub Pages (enlace en la descripción del repositorio).
- **Sin internet:** descargar el repositorio y abrir `docs/index.html` en el navegador. Cada archivo de `docs/` funciona por sí solo.

## Estructura

```
src/        Código fuente: un HTML por prototipo + estilos (common.css) y lógica compartida (common.js)
build.py    Ensambla cada prototipo en un único HTML autocontenido
docs/       Prototipos ensamblados (lo que publica GitHub Pages)
```

Para regenerar `docs/` después de modificar `src/`:

```
python3 build.py
```

## Notas

- Nexo Salud EPS es una empresa ficticia. Todos los datos (asegurados, RUC, comprobantes, montos) son de prueba.
- Los prototipos simulan las integraciones (SUNAT, notificaciones, pagos); no se conectan a servicios reales.
- Las mejoras aplicadas tras la prueba de usabilidad del 11 de diciembre de 2026 están descritas en la sección 8.7 del informe.

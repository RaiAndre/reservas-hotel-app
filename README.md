# reservas-hotel-app

Aplicación para la gestión y reserva de habitaciones de hotel, control de disponibilidad por fechas, administración de huéspedes y consulta de estados de reserva.

## Características principales

- **Búsqueda y disponibilidad:** Consulta de habitaciones disponibles según rango de fechas, capacidad y tipo de habitación.
- **Gestión de reservas:** Creación, modificación, cancelación y consulta de reservas con validación de solapamiento de fechas.
- **Administración de habitaciones:** Alta, edición, cambio de estado (disponible, ocupada, mantenimiento) y tarifas.
- **Registro de huéspedes:** Almacenamiento y consulta de datos de contacto e historial de estancias.

## Arquitectura y stack sugerido

> Ajusta esta sección según las tecnologías reales de tu repositorio.

- **Frontend:** React / Next.js / TypeScript
- **Backend:** Node.js (Express / NestJS) o Python (FastAPI / Django)
- **Base de datos:** PostgreSQL / MySQL
- **Pruebas:** Jest / Pytest / Postman o Cypress (según corresponda)

## Estructura del proyecto

```text
reservas-hotel-app/
├── src/                # Código fuente principal (controladores, servicios, modelos, vistas)
├── tests/              # Pruebas unitarias, de integración o end-to-end
├── docs/               # Documentación técnica, diagramas o especificaciones de API
├── .env.example        # Plantilla de variables de entorno
├── package.json        # Dependencias y scripts (si aplica)
└── README.md
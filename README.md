# 🏨 Sistema de Gestión - Reservas Hotel

Aplicación para la gestión y reserva de habitaciones de hotel, control de disponibilidad por fechas, administración de huéspedes y consulta de estados de reserva.

![GitHub repo size](https://img.shields.io/github/repo-size/RaiAndre/reservas-hotel-app?color=blue)
![GitHub branch checks state](https://img.shields.io/github/actions/workflow/status/RaiAndre/reservas-hotel-app/ci.yml?branch=main)

Módulo core para la administración, cálculo de métricas financieras y generación de reportes del sistema de reservas hoteleras.

---

## 🚀 Características
- **Módulo de Reportes:** Cálculo consolidado de ventas, promedios y exportaciones (`reportes.py`).
- **Registro de Huéspedes:** Gestión de ingreso y validación de usuarios (`registro_usuario.py`).
- **Control de Calidad:** Verificación de sintaxis automatizada mediante GitHub Actions.

---

## 🛠️ Tecnologías utilizadas
- **Lenguaje:** Python 3.10+
- **VCS:** Git & GitHub
- **Automatización:** GitHub Actions (CI)

---

## 💻 Instalación y Uso Local

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/RaiAndre/reservas-hotel-app.git
   cd reservas-hotel-app

```text
reservas-hotel-app/
├── src/                # Código fuente principal (controladores, servicios, modelos, vistas)
├── tests/              # Pruebas unitarias, de integración o end-to-end
├── docs/               # Documentación técnica, diagramas o especificaciones de API
├── .env.example        # Plantilla de variables de entorno
├── package.json        # Dependencias y scripts (si aplica)
└── README.md
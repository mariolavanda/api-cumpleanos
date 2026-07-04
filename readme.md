# API de Saludos de Cumpleaños

## Descripción
Esta API es una herramienta funcional para gestionar saludos personalizados con validación de datos en tiempo real. Fue diseñada siguiendo una arquitectura modular para facilitar la escalabilidad y el mantenimiento del código, permitiendo separar la lógica de negocio de la interfaz de usuario.

## Características Principales
*   **Arquitectura Modular:** Separación clara entre rutas (endpoints), modelos (esquemas) y la interfaz de usuario.
*   **Validación de Datos (Data Integrity):**
    *   Verificación de longitud mínima (3 caracteres) y máxima (20 caracteres).
    *   Filtro anti-spam: detecta secuencias de 5 o más consonantes.
    *   Filtro de integridad: evita secuencias de 3 o más letras iguales consecutivas.
*   **Interfaz Minimalista:** Diseño enfocado en la usabilidad con una estética limpia y moderna.

## Estructura del Proyecto
```text
/
├── api/
│   └── endpoints.py      # Lógica de las rutas y validaciones
├── models/
│   └── schemas.py        # Definición de estructuras de datos
├── static/
│   └── index.html        # Interfaz de usuario (Frontend)
└── main.py               # Punto de entrada y configuración del servidor

## Requisitos
* Python 3.x
* FastAPI
* Uvicorn

## 🚀 Quick Start
¿Quieres probarlo ya? Sigue estos pasos en tu terminal:

1. **Instala las dependencias necesarias:**
   ```bash
   pip install fastapi uvicorn
2. **Lanza el servidor:**
   ```bash
   python -m uvicorn main:app --reload
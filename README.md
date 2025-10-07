# Sistema de Gestión de Asesorías

## Descripción
Sistema web para gestionar solicitudes de asesorías entre usuarios. Permite crear, editar, visualizar y eliminar asesorías, así como asignar tutores a las mismas.

## Arquitectura - Patrón MVC

El proyecto sigue el patrón **Modelo-Vista-Controlador (MVC)** para una separación clara de responsabilidades:

### 📁 Estructura del Proyecto

```
certificacion/
├── base/
│   ├── config/
│   │   └── mysqlconnection.py      # Configuración de conexión a BD
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── user_controller.py       # Controlador de usuarios
│   │   └── asesoria_controller.py   # Controlador de asesorías
│   ├── models/
│   │   ├── user.py                  # Modelo User
│   │   └── asesoria.py              # Modelo Asesoria
│   └── templates/
│       ├── layout.html              # Template base
│       ├── login.html               # Login
│       ├── register.html            # Registro
│       ├── asesorias.html           # Lista de asesorías
│       ├── create_asesoria.html     # Crear asesoría
│       ├── edit_asesoria.html       # Editar asesoría
│       └── detail_asesoria.html     # Detalle de asesoría
├── static/
│   └── css/
│       └── style.css                # Estilos CSS
├── db/
│   └── certscript.sql               # Script de creación de BD
├── server.py                        # Punto de entrada - Rutas Flask
└── requirements.txt                 # Dependencias Python
```

### 🏗️ Componentes MVC

#### **Modelos (Models)**
Los modelos manejan la lógica de datos y las operaciones de base de datos:

- **`User` (base/models/user.py)**
  - `validate_registration()`: Valida datos de registro
  - `create()`: Crea nuevo usuario
  - `get_by_email()`: Busca usuario por email
  - `get_by_id()`: Busca usuario por ID
  - `get_all_except()`: Obtiene todos los usuarios excepto uno (útil para lista de tutores)

- **`Asesoria` (base/models/asesoria.py)**
  - `validate()`: Valida datos de asesoría
  - `create()`: Crea nueva asesoría
  - `get_all_future()`: Obtiene asesorías futuras con JOIN
  - `get_by_id()`: Busca asesoría por ID con información de tutor y solicitante
  - `update()`: Actualiza asesoría
  - `delete()`: Elimina asesoría

#### **Controladores (Controllers)**
Los controladores manejan la lógica de negocio y coordinan entre modelos y vistas:

- **`UserController` (base/controllers/user_controller.py)**
  - `register_form()`: Muestra formulario de registro
  - `register()`: Procesa registro de usuario
  - `login_form()`: Muestra formulario de login
  - `login()`: Procesa inicio de sesión
  - `logout()`: Cierra sesión

- **`AsesoriaController` (base/controllers/asesoria_controller.py)**
  - `index()`: Lista todas las asesorías futuras
  - `create_form()`: Muestra formulario de creación
  - `create()`: Procesa creación de asesoría
  - `detail()`: Muestra detalles de una asesoría
  - `edit_form()`: Muestra formulario de edición
  - `update()`: Procesa actualización
  - `delete()`: Elimina asesoría

#### **Vistas (Views/Templates)**
Templates HTML que renderizan la interfaz de usuario con Jinja2.

#### **Rutas (server.py)**
Define las rutas Flask que conectan URLs con los controladores:
- Maneja peticiones HTTP (GET/POST)
- Aplica decoradores (ej: `@login_required`)
- Delega la lógica a los controladores

## 🔧 Configuración

### Requisitos
- Python 3.8+
- MySQL
- pip

### Instalación

1. **Clonar o descargar el proyecto**

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar base de datos**
   - Crear la base de datos ejecutando el script:
     ```bash
     mysql -u root -p < db/certscript.sql
     ```
   - Configurar credenciales en `base/config/mysqlconnection.py`

4. **Ejecutar servidor**
   ```bash
   python server.py
   ```
   O usar el archivo batch (Windows):
   ```bash
   run_server.bat
   ```

5. **Acceder a la aplicación**
   - Abrir navegador en: `http://localhost:5000`

## 🐛 Problemas Resueltos

### Problema: Usuario registrado aparecía en la sección de tutores

**Causa:** En el template `create_asesoria.html` había opciones hardcodeadas con valores vacíos:
```html
<option value="">-- Juan--</option>
<option value="">-- Javiera--</option>
<!-- ... más opciones hardcodeadas -->
```

**Solución:**
1. Eliminadas las opciones hardcodeadas del template
2. El método `User.get_all_except(user_id)` ya excluía correctamente al usuario actual
3. Los templates ahora solo muestran los usuarios que vienen de la base de datos
4. Se agregó validación para mostrar mensaje cuando no hay tutores disponibles

## ✨ Mejoras Implementadas

### 1. **Arquitectura MVC Completa**
   - Separación clara de responsabilidades
   - Código más mantenible y escalable
   - Facilita testing unitario

### 2. **Modelos Mejorados**
   - Documentación completa con docstrings
   - Validaciones robustas
   - Queries SQL optimizadas con JOINs
   - Manejo adecuado de tutores opcionales

### 3. **Controladores Nuevos**
   - Lógica de negocio centralizada
   - Manejo de errores consistente
   - Verificación de permisos
   - Reutilizable

### 4. **Templates Mejorados**
   - Interfaz más limpia
   - Tabla en lugar de lista para asesorías
   - Información completa de tutor y solicitante
   - Mejor UX con validaciones HTML5
   - Mensajes informativos

### 5. **Seguridad**
   - Verificación de permisos en edición/eliminación
   - Contraseñas hasheadas
   - Decorador `@login_required` con `@wraps`
   - Validación de entrada de datos

## 📊 Base de Datos

### Tablas

**users**
- `id`: INT UNSIGNED (PK)
- `first_name`: VARCHAR(100)
- `last_name`: VARCHAR(100)
- `email`: VARCHAR(255) UNIQUE
- `password`: VARCHAR(255)
- `created_at`: DATETIME
- `updated_at`: DATETIME

**asesorias**
- `id`: INT UNSIGNED (PK)
- `title`: VARCHAR(200)
- `date`: DATETIME
- `duration`: DECIMAL(4,2)
- `notes`: VARCHAR(255)
- `tutor_id`: INT UNSIGNED (FK a users, nullable)
- `requester_id`: INT UNSIGNED (FK a users)
- `created_at`: DATETIME
- `updated_at`: DATETIME

### Relaciones
- Una asesoría tiene un **solicitante** (requester) - relación obligatoria
- Una asesoría puede tener un **tutor** - relación opcional
- Ambas relaciones apuntan a la tabla `users`

## 🚀 Funcionalidades

- ✅ Registro de usuarios con validación
- ✅ Login/Logout con sesiones
- ✅ Crear asesorías con tutor opcional
- ✅ Editar asesorías (solo el creador)
- ✅ Eliminar asesorías (solo el creador)
- ✅ Ver detalles de asesorías
- ✅ Listar asesorías futuras
- ✅ Selección de tutores (excluyendo al usuario actual)
- ✅ Validación de fechas (no permite fechas pasadas)
- ✅ Validación de duración (máximo 8 horas)

## 📝 Notas Técnicas

- **Flask**: Framework web minimalista
- **MySQL**: Base de datos relacional
- **Jinja2**: Motor de templates
- **Werkzeug**: Utilidades para hash de contraseñas
- **Session**: Gestión de sesiones del lado del servidor

## 🔮 Mejoras Futuras Sugeridas

1. Implementar roles (Admin, Tutor, Estudiante)
2. Sistema de notificaciones
3. Calendario visual de asesorías
4. Búsqueda y filtros avanzados
5. API REST para integración
6. Tests unitarios y de integración
7. Paginación de asesorías
8. Exportar asesorías a PDF/Excel
9. Sistema de calificación de tutores
10. Integración con calendario (Google Calendar, etc.)

## 👨‍💻 Autor

Proyecto de certificación - Sistema de Gestión de Asesorías

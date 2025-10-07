# ============================================
# CONFIGURACIÓN DE BASE DE DATOS
# ============================================
# Edita estos valores según tu configuración de MySQL

# Configuración para Windows con XAMPP/WAMP/MAMP
MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'root'  # ← CAMBIAR AQUÍ: Pon tu contraseña de MySQL
MYSQL_DB = 'certificacion_db'
MYSQL_PORT = 3306

# ============================================
# INSTRUCCIONES
# ============================================
# 
# 1. Si usas XAMPP:
#    - Usuario: root
#    - Contraseña: (vacía por defecto) → cambiar a ''
#
# 2. Si usas WAMP:
#    - Usuario: root
#    - Contraseña: (vacía por defecto) → cambiar a ''
#
# 3. Si instalaste MySQL directo:
#    - Usuario: root
#    - Contraseña: la que configuraste durante instalación
#
# 4. Para usar variables de entorno en lugar de este archivo:
#    - Configurar en PowerShell:
#      $env:MYSQL_PASSWORD="tu_contraseña"
#    - O agregar al Path del sistema
#
# ============================================

# Ejemplo de configuraciones comunes:

# XAMPP (sin contraseña):
# MYSQL_PASSWORD = ''

# MySQL directo (con contraseña):
# MYSQL_PASSWORD = 'root'

# Producción (usar variables de entorno):
# No editar este archivo, configurar variables de entorno del sistema

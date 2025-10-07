import os
import pymysql
from pymysql.cursors import DictCursor

# Intentar importar configuración local, si no existe usar valores por defecto
try:
	from base.config.db_config import MYSQL_HOST as DEFAULT_HOST, MYSQL_USER as DEFAULT_USER, \
		MYSQL_PASSWORD as DEFAULT_PASSWORD, MYSQL_DB as DEFAULT_DB
except ImportError:
	# Valores por defecto si no existe db_config.py
	DEFAULT_HOST = 'localhost'
	DEFAULT_USER = 'root'
	DEFAULT_PASSWORD = ''  # ← CAMBIAR AQUÍ si no tienes db_config.py
	DEFAULT_DB = 'certificacion_db'


def connectToMySQL(db=None):
	"""
	Crea una conexión a MySQL.
	
	Orden de prioridad para la configuración:
	  1. Variables de entorno (MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB)
	  2. Archivo db_config.py
	  3. Valores por defecto en este archivo
	
	Args:
	  db (str): Nombre de la base de datos
	
	Returns:
	  SQLConnection: Objeto de conexión
	"""
	# === CONFIGURACIÓN DE CONEXIÓN ===
	host = os.getenv('MYSQL_HOST', DEFAULT_HOST)
	user = os.getenv('MYSQL_USER', DEFAULT_USER)
	password = os.getenv('MYSQL_PASSWORD', DEFAULT_PASSWORD)
	database = db or os.getenv('MYSQL_DB', DEFAULT_DB)
	# ==================================

	if not database:
		raise ValueError('Database name must be provided')

	try:
		connection = pymysql.connect(
			host=host,
			user=user,
			password=password,
			db=database,
			charset='utf8mb4',
			cursorclass=DictCursor
		)
		return SQLConnection(connection)
	except pymysql.err.OperationalError as e:
		error_code = e.args[0] if e.args else 0
		print(f"\n{'='*60}")
		print(f"❌ ERROR DE CONEXIÓN A MYSQL")
		print(f"{'='*60}")
		print(f"Host:     {host}")
		print(f"User:     {user}")
		print(f"Database: {database}")
		print(f"Error:    {e}")
		print(f"{'='*60}")
		
		if error_code == 1045:
			print(f"💡 SOLUCIÓN - Contraseña incorrecta o no configurada:")
			print(f"   Opción 1: Editar base/config/db_config.py")
			print(f"             MYSQL_PASSWORD = 'tu_contraseña_de_mysql'")
			print(f"   Opción 2: Editar base/config/mysqlconnection.py línea 15")
			print(f"             DEFAULT_PASSWORD = 'tu_contraseña_de_mysql'")
			print(f"   Opción 3: Si usas XAMPP sin contraseña, cambiar a:")
			print(f"             DEFAULT_PASSWORD = ''")
		elif error_code == 2003:
			print(f"💡 SOLUCIÓN - MySQL no está corriendo:")
			print(f"   1. Inicia MySQL desde XAMPP/WAMP")
			print(f"   2. O inicia el servicio MySQL")
		elif error_code == 1049:
			print(f"💡 SOLUCIÓN - Base de datos no existe:")
			print(f"   Ejecuta el script: db/certscript.sql")
			print(f"   mysql -u root -p < db/certscript.sql")
		
		print(f"{'='*60}\n")
		raise


class SQLConnection:
	def __init__(self, conn):
		self.conn = conn

	def query_db(self, query, data=None):
		with self.conn.cursor() as cursor:
			cursor.execute(query, data or {})
			if query.strip().lower().startswith('select'):
				result = cursor.fetchall()
			else:
				self.conn.commit()
				result = cursor.lastrowid
		return result

from base.config.mysqlconnection import connectToMySQL
import re

EMAIL_REGEX = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
DB = 'certificacion_db'


class User:
    """Modelo para la tabla users"""
    
    @staticmethod
    def validate_registration(data):
        """
        Valida los datos de registro de un nuevo usuario
        
        Args:
            data (dict): Diccionario con los datos del usuario
        
        Returns:
            tuple: (es_válido: bool, errores: list)
        """
        errors = []
        
        # Validar nombre
        if not data.get('first_name') or len(data['first_name']) < 2:
            errors.append('El nombre debe tener al menos 2 caracteres')
        
        # Validar apellido
        if not data.get('last_name') or len(data['last_name']) < 2:
            errors.append('El apellido debe tener al menos 2 caracteres')
        
        # Validar email
        if not data.get('email') or not EMAIL_REGEX.match(data['email']):
            errors.append('Email inválido')
        else:
            # Verificar que el email no esté registrado
            existing = User.get_by_email({'email': data['email']})
            if existing:
                errors.append('El email ya está registrado')
        
        # Validar contraseña
        if not data.get('password'):
            errors.append('La contraseña es obligatoria')
        elif len(data['password']) < 6:
            errors.append('La contraseña debe tener al menos 6 caracteres')
        
        # Validar confirmación de contraseña
        if data.get('password') != data.get('confirm'):
            errors.append('La confirmación de la contraseña no coincide')
        
        return (len(errors) == 0, errors)

    @staticmethod
    def create(data):
        """
        Crea un nuevo usuario en la base de datos
        
        Args:
            data (dict): Diccionario con first_name, last_name, email, password
        
        Returns:
            int: ID del usuario creado
        """
        query = """
            INSERT INTO users (first_name, last_name, email, password, created_at, updated_at)
            VALUES (%(first_name)s, %(last_name)s, %(email)s, %(password)s, NOW(), NOW());
        """
        return connectToMySQL(DB).query_db(query, data)

    @staticmethod
    def get_by_email(data):
        """
        Busca un usuario por su email
        
        Args:
            data (dict): Diccionario con el email
        
        Returns:
            dict: Usuario encontrado o None
        """
        query = "SELECT * FROM users WHERE email = %(email)s LIMIT 1;"
        result = connectToMySQL(DB).query_db(query, data)
        return result[0] if result else None

    @staticmethod
    def get_by_id(data):
        """
        Busca un usuario por su ID
        
        Args:
            data (dict): Diccionario con el id
        
        Returns:
            dict: Usuario encontrado o None
        """
        query = """
            SELECT id, first_name, last_name, email
            FROM users
            WHERE id = %(id)s
            LIMIT 1;
        """
        result = connectToMySQL(DB).query_db(query, data)
        return result[0] if result else None

    @staticmethod
    def get_all_except(user_id):
        """
        Obtiene todos los usuarios excepto el especificado
        Útil para obtener lista de tutores disponibles
        
        Args:
            user_id (int): ID del usuario a excluir
        
        Returns:
            list: Lista de usuarios (dicts)
        """
        query = """
            SELECT id, first_name, last_name
            FROM users
            WHERE id != %(id)s
            ORDER BY first_name, last_name;
        """
        return connectToMySQL(DB).query_db(query, {'id': user_id or 0})

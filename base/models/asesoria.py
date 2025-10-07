from base.config.mysqlconnection import connectToMySQL
from datetime import datetime

DB = 'certificacion_db'


class Asesoria:
    """Modelo para la tabla asesorias"""
    
    @staticmethod
    def validate(data):
        """
        Valida los datos de una asesoría
        
        Args:
            data (dict): Diccionario con los datos de la asesoría
        
        Returns:
            tuple: (es_válido: bool, errores: list)
        """
        errors = []
        
        # Validar título
        if not data.get('title'):
            errors.append('El título es obligatorio')
        elif len(data['title']) < 3:
            errors.append('El título debe tener al menos 3 caracteres')
        
        # Validar fecha
        if not data.get('date'):
            errors.append('La fecha es obligatoria')
        else:
            try:
                date_obj = datetime.fromisoformat(data['date'])
                # No permitir fechas pasadas
                if date_obj < datetime.now():
                    errors.append('No puedes usar una fecha en el pasado')
            except (ValueError, TypeError):
                errors.append('Formato de fecha inválido')
        
        # Validar duración
        if not data.get('duration'):
            errors.append('La duración es obligatoria')
        else:
            try:
                duration = float(data['duration'])
                if duration <= 0:
                    errors.append('La duración debe ser un número positivo')
                elif duration > 8:
                    errors.append('La duración no puede ser mayor a 8 horas')
            except (ValueError, TypeError):
                errors.append('La duración debe ser un número')
        
        # Validar notas (opcional)
        if data.get('notes') and len(data['notes']) > 255:
            errors.append('Las notas no pueden tener más de 255 caracteres')
        
        # Validar requester_id
        if not data.get('requester_id'):
            errors.append('No se pudo identificar al solicitante')
        
        return (len(errors) == 0, errors)

    @staticmethod
    def create(data):
        """
        Crea una nueva asesoría en la base de datos
        
        Args:
            data (dict): Diccionario con title, date, duration, notes, tutor_id, requester_id
        
        Returns:
            int: ID de la asesoría creada
        """
        query = """
            INSERT INTO asesorias (title, date, duration, notes, tutor_id, requester_id, created_at, updated_at)
            VALUES (%(title)s, %(date)s, %(duration)s, %(notes)s, %(tutor_id)s, %(requester_id)s, NOW(), NOW());
        """
        return connectToMySQL(DB).query_db(query, data)

    @staticmethod
    def get_all_future():
        """
        Obtiene todas las asesorías futuras (fecha >= ahora)
        
        Returns:
            list: Lista de asesorías con información del solicitante
        """
        query = """
            SELECT a.*, 
                   u.first_name as requester_name,
                   u.last_name as requester_lastname,
                   t.first_name as tutor_name,
                   t.last_name as tutor_lastname
            FROM asesorias a
            JOIN users u ON a.requester_id = u.id
            LEFT JOIN users t ON a.tutor_id = t.id
            WHERE a.date >= NOW()
            ORDER BY a.date ASC;
        """
        return connectToMySQL(DB).query_db(query)

    @staticmethod
    def get_by_id(data):
        """
        Busca una asesoría por su ID
        
        Args:
            data (dict): Diccionario con el id
        
        Returns:
            dict: Asesoría encontrada o None
        """
        query = """
            SELECT a.*, 
                   u.first_name as requester_name,
                   u.last_name as requester_lastname,
                   t.first_name as tutor_name,
                   t.last_name as tutor_lastname
            FROM asesorias a
            JOIN users u ON a.requester_id = u.id
            LEFT JOIN users t ON a.tutor_id = t.id
            WHERE a.id = %(id)s
            LIMIT 1;
        """
        result = connectToMySQL(DB).query_db(query, data)
        return result[0] if result else None

    @staticmethod
    def update(data):
        """
        Actualiza una asesoría existente
        
        Args:
            data (dict): Diccionario con id, title, date, duration, notes, tutor_id
        
        Returns:
            bool: True si se actualizó correctamente
        """
        query = """
            UPDATE asesorias
            SET title = %(title)s,
                date = %(date)s,
                duration = %(duration)s,
                notes = %(notes)s,
                tutor_id = %(tutor_id)s,
                updated_at = NOW()
            WHERE id = %(id)s;
        """
        return connectToMySQL(DB).query_db(query, data)

    @staticmethod
    def delete(data):
        """
        Elimina una asesoría
        
        Args:
            data (dict): Diccionario con el id
        
        Returns:
            bool: True si se eliminó correctamente
        """
        query = "DELETE FROM asesorias WHERE id = %(id)s;"
        return connectToMySQL(DB).query_db(query, data)
    
    @staticmethod
    def is_owner(asesoria_id, user_id):
        """
        Verifica si un usuario es el dueño de una asesoría
        
        Args:
            asesoria_id (int): ID de la asesoría
            user_id (int): ID del usuario
        
        Returns:
            bool: True si el usuario es el dueño
        """
        try:
            query = """
                SELECT id FROM asesorias 
                WHERE id = %(asesoria_id)s AND requester_id = %(user_id)s
                LIMIT 1;
            """
            result = connectToMySQL(DB).query_db(query, {
                'asesoria_id': asesoria_id,
                'user_id': user_id
            })
            return result is not None and len(result) > 0
        except Exception as e:
            print(f"Error al verificar propiedad de asesoría: {e}")
            return False

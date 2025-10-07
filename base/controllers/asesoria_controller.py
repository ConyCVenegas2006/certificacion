from flask import render_template, request, redirect, session, url_for, flash
from base.models.asesoria import Asesoria
from base.models.user import User


class AsesoriaController:
    """Controlador para las operaciones relacionadas con asesorías"""
    
    @staticmethod
    def index():
        """Muestra todas las asesorías futuras"""
        asesorias = Asesoria.get_all_future()
        return render_template('asesorias.html', 
                             asesorias=asesorias,
                             user_id=session.get('user_id'),
                             user_name=session.get('user_name'))
    
    @staticmethod
    def create_form():
        """Muestra el formulario para crear una nueva asesoría"""
        # Obtener todos los tutores excepto el usuario actual
        tutors = User.get_all_except(session.get('user_id'))
        return render_template('create_asesoria.html', tutors=tutors)
    
    @staticmethod
    def create():
        """Procesa la creación de una nueva asesoría"""
        # Extraer y limpiar datos del formulario
        data = AsesoriaController._extract_form_data()
        data['requester_id'] = session['user_id']
        
        # Validar tutor_id si se proporcionó
        if data.get('tutor_id') and not User.exists(data['tutor_id']):
            flash('El tutor seleccionado no existe', 'danger')
            tutors = User.get_all_except(session['user_id'])
            return render_template('create_asesoria.html', data=data, tutors=tutors)
        
        # Validar datos
        valid, errors = Asesoria.validate(data)
        if not valid:
            for error in errors:
                flash(error, 'danger')
            tutors = User.get_all_except(session['user_id'])
            return render_template('create_asesoria.html', data=data, tutors=tutors)
        
        # Crear asesoría
        result = Asesoria.create(data)
        if result:
            flash('Asesoría creada exitosamente', 'success')
            return redirect(url_for('asesorias'))
        else:
            flash('Error al crear la asesoría. Intenta nuevamente.', 'danger')
            tutors = User.get_all_except(session['user_id'])
            return render_template('create_asesoria.html', data=data, tutors=tutors)
    
    @staticmethod
    def detail(asesoria_id):
        """Muestra los detalles de una asesoría"""
        asesoria = Asesoria.get_by_id({'id': asesoria_id})
        if not asesoria:
            flash('Asesoría no encontrada', 'warning')
            return redirect(url_for('asesorias'))
        
        return render_template('detail_asesoria.html', 
                             a=asesoria,
                             user_id=session.get('user_id'))
    
    @staticmethod
    def edit_form(asesoria_id):
        """Muestra el formulario para editar una asesoría"""
        asesoria = Asesoria.get_by_id({'id': asesoria_id})
        if not asesoria:
            flash('Asesoría no encontrada', 'warning')
            return redirect(url_for('asesorias'))
        
        # Verificar permisos usando el nuevo método del modelo
        if not Asesoria.is_owner(asesoria_id, session['user_id']):
            flash('No tienes permiso para editar esta asesoría', 'danger')
            return redirect(url_for('asesorias'))
        
        # Formatear la fecha para el input datetime-local (YYYY-MM-DDTHH:MM)
        if asesoria.get('date'):
            asesoria['date'] = asesoria['date'].strftime('%Y-%m-%dT%H:%M')
        
        # Obtener tutores disponibles
        tutors = User.get_all_except(session['user_id'])
        return render_template('edit_asesoria.html', data=asesoria, tutors=tutors)
    
    @staticmethod
    def update(asesoria_id):
        """Procesa la actualización de una asesoría"""
        # Verificar que la asesoría existe
        asesoria = Asesoria.get_by_id({'id': asesoria_id})
        if not asesoria:
            flash('Asesoría no encontrada', 'warning')
            return redirect(url_for('asesorias'))
        
        # Verificar permisos usando el nuevo método del modelo
        if not Asesoria.is_owner(asesoria_id, session['user_id']):
            flash('No tienes permiso para editar esta asesoría', 'danger')
            return redirect(url_for('asesorias'))
        
        # Extraer y limpiar datos del formulario
        data = AsesoriaController._extract_form_data()
        data['id'] = asesoria_id
        data['requester_id'] = session['user_id']
        
        # Validar tutor_id si se proporcionó
        if data.get('tutor_id') and not User.exists(data['tutor_id']):
            flash('El tutor seleccionado no existe', 'danger')
            tutors = User.get_all_except(session['user_id'])
            return render_template('edit_asesoria.html', data=data, tutors=tutors)
        
        # Validar datos
        valid, errors = Asesoria.validate(data)
        if not valid:
            for error in errors:
                flash(error, 'danger')
            tutors = User.get_all_except(session['user_id'])
            return render_template('edit_asesoria.html', data=data, tutors=tutors)
        
        # Actualizar asesoría
        if Asesoria.update(data):
            flash('Asesoría actualizada exitosamente', 'success')
            return redirect(url_for('asesorias'))
        else:
            flash('Error al actualizar la asesoría. Intenta nuevamente.', 'danger')
            tutors = User.get_all_except(session['user_id'])
            return render_template('edit_asesoria.html', data=data, tutors=tutors)
    
    @staticmethod
    def delete(asesoria_id):
        """Elimina una asesoría"""
        # Verificar que la asesoría existe
        asesoria = Asesoria.get_by_id({'id': asesoria_id})
        if not asesoria:
            flash('Asesoría no encontrada', 'warning')
            return redirect(url_for('asesorias'))
        
        # Verificar permisos usando el nuevo método del modelo
        if not Asesoria.is_owner(asesoria_id, session['user_id']):
            flash('No tienes permiso para eliminar esta asesoría', 'danger')
            return redirect(url_for('asesorias'))
        
        # Eliminar asesoría
        if Asesoria.delete({'id': asesoria_id}):
            flash('Asesoría eliminada exitosamente', 'info')
        else:
            flash('Error al eliminar la asesoría', 'danger')
        
        return redirect(url_for('asesorias'))
    
    @staticmethod
    def _extract_form_data():
        """
        Método auxiliar privado para extraer y limpiar datos del formulario
        Reduce duplicación de código entre create() y update()
        
        Returns:
            dict: Diccionario con los datos limpios del formulario
        """
        tutor_id = request.form.get('tutor_id', '').strip()
        return {
            'title': request.form.get('title', '').strip(),
            'date': request.form.get('date', '').strip(),
            'duration': request.form.get('duration', '').strip(),
            'notes': request.form.get('notes', '').strip(),
            'tutor_id': int(tutor_id) if tutor_id else None
        }

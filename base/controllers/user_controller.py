from flask import render_template, request, redirect, session, url_for, flash
from base.models.user import User
from werkzeug.security import generate_password_hash, check_password_hash


class UserController:
    """Controlador para las operaciones relacionadas con usuarios"""
    
    @staticmethod
    def register_form():
        """Muestra el formulario de registro"""
        return render_template('register.html')
    
    @staticmethod
    def register():
        """Procesa el registro de un nuevo usuario"""
        data = {
            'first_name': request.form.get('first_name', '').strip(),
            'last_name': request.form.get('last_name', '').strip(),
            'email': request.form.get('email', '').strip().lower(),
            'password': request.form.get('password', ''),
            'confirm': request.form.get('confirm', '')
        }
        
        # Validar datos
        valid, errors = User.validate_registration(data)
        if not valid:
            for error in errors:
                flash(error, 'danger')
            return render_template('register.html', data=data)
        
        # Crear usuario
        pw_hash = generate_password_hash(data['password'])
        user_id = User.create({
            'first_name': data['first_name'],
            'last_name': data['last_name'],
            'email': data['email'],
            'password': pw_hash
        })
        
        # Iniciar sesión automáticamente
        session['user_id'] = user_id
        session['user_name'] = data['first_name']
        flash('Registro exitoso. ¡Bienvenido/a!', 'success')
        return redirect(url_for('asesorias'))
    
    @staticmethod
    def login_form():
        """Muestra el formulario de inicio de sesión"""
        return render_template('login.html')
    
    @staticmethod
    def login():
        """Procesa el inicio de sesión"""
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        
        # Buscar usuario por email
        user = User.get_by_email({'email': email})
        if not user:
            flash('Email no registrado', 'danger')
            return render_template('login.html')
        
        # Verificar contraseña
        if not check_password_hash(user['password'], password):
            flash('Contraseña incorrecta', 'danger')
            return render_template('login.html')
        
        # Iniciar sesión
        session['user_id'] = user['id']
        session['user_name'] = user['first_name']
        flash('Has iniciado sesión', 'success')
        return redirect(url_for('asesorias'))
    
    @staticmethod
    def logout():
        """Cierra la sesión del usuario"""
        session.clear()
        flash('Sesión cerrada', 'info')
        return redirect(url_for('login'))

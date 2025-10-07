from flask import Flask, redirect, session, url_for, flash, request
from functools import wraps
from base.controllers import UserController, AsesoriaController

app = Flask(__name__, template_folder='base/templates', static_folder='static')
app.secret_key = 'cambiar_por_una_secreta_muy_segura_en_produccion'


def login_required(f):
    """Decorador para proteger rutas que requieren autenticación"""
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            flash('Debes iniciar sesión para ver esa página', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper


# ============================================
# RUTAS DE INICIO
# ============================================

@app.route('/')
def index():
    """Ruta principal - redirige a asesorías si hay sesión activa, sino al login"""
    if 'user_id' in session:
        return redirect(url_for('asesorias'))
    return redirect(url_for('login'))


# ============================================
# RUTAS DE AUTENTICACIÓN - Usuario
# ============================================

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registro de nuevos usuarios"""
    if request.method == 'POST':
        return UserController.register()
    return UserController.register_form()


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Inicio de sesión"""
    if request.method == 'POST':
        return UserController.login()
    return UserController.login_form()


@app.route('/logout')
def logout():
    """Cierre de sesión"""
    return UserController.logout()


# ============================================
# RUTAS DE ASESORÍAS
# ============================================

@app.route('/asesorias')
@login_required
def asesorias():
    """Lista de asesorías futuras"""
    return AsesoriaController.index()


@app.route('/asesorias/new', methods=['GET', 'POST'])
@login_required
def new_asesoria():
    """Crear nueva asesoría"""
    if request.method == 'POST':
        return AsesoriaController.create()
    return AsesoriaController.create_form()


@app.route('/asesorias/<int:aid>')
@login_required
def detail_asesoria(aid):
    """Ver detalles de una asesoría"""
    return AsesoriaController.detail(aid)


@app.route('/asesorias/<int:aid>/edit', methods=['GET', 'POST'])
@login_required
def edit_asesoria(aid):
    """Editar una asesoría existente"""
    if request.method == 'POST':
        return AsesoriaController.update(aid)
    return AsesoriaController.edit_form(aid)


@app.route('/asesorias/<int:aid>/delete', methods=['POST'])
@login_required
def delete_asesoria(aid):
    """Eliminar una asesoría"""
    return AsesoriaController.delete(aid)


@app.route('/asesorias/<int:aid>/update-tutor', methods=['POST'])
@login_required
def update_tutor_asesoria(aid):
    """Actualizar solo el tutor de una asesoría"""
    return AsesoriaController.update_tutor(aid)


if __name__ == '__main__':
	app.run(debug=True)


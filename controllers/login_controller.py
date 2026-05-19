from flask import Blueprint, render_template, request, redirect
from werkzeug.security import generate_password_hash, check_password_hash
from database import db
from models.user import User

login_bp = Blueprint('login', __name__)

#LOGIN
@login_bp.route('/login')
def login():
    return render_template('login/login.html')

#REGISTRO
@login_bp.route('/registro')
def registro():
    return render_template('login/registro.html')

#GUARDAR USUARIO
@login_bp.route('/guardar_usuario', methods=['POST'])
def guardar_usuario():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    password_encriptado = generate_password_hash(password)
    usuario = User(
        username=username,
        email=email,
        password=password_encriptado
    )
    db.session.add(usuario)
    db.session.commit()
    return redirect('/login')

#VALIDAR LOGIN
@login_bp.route('/validar_login', methods=['POST'])
def validar_login():
    email = request.form['email']
    password = request.form['password']
    usuario = User.query.filter_by(email=email).first()
    if usuario and check_password_hash(usuario.password, password):
        return redirect('/')
    else:
        return "Correo o contraseña incorrectos"
from flask import Blueprint, render_template, request, redirect
from database import db
from models.paciente import Paciente

paciente_bp = Blueprint('paciente', __name__)

#LISTAR
@paciente_bp.route('/pacientes')
def listar_pacientes():
    pacientes = Paciente.query.all()
    return render_template(
        'pacientes/listar.html',
        pacientes=pacientes
    )

#FORMULARIO
@paciente_bp.route('/pacientes/nuevo')
def nuevo_paciente():
    return render_template(
        'pacientes/nuevo.html'
    )

#GUARDAR
@paciente_bp.route('/pacientes/guardar', methods=['POST'])
def guardar_paciente():
    paciente = Paciente(
        nombre=request.form['nombre'],
        edad=request.form['edad'],
        direccion=request.form['direccion'],
        telefono=request.form['telefono']
    )
    db.session.add(paciente)
    db.session.commit()
    return redirect('/pacientes')

#EDITAR
@paciente_bp.route('/pacientes/editar/<int:id>')
def editar_paciente(id):
    paciente = Paciente.query.get(id)
    return render_template(
        'pacientes/editar.html',
        paciente=paciente
    )

#ACTUALIZAR
@paciente_bp.route('/pacientes/actualizar/<int:id>', methods=['POST'])
def actualizar_paciente(id):
    paciente = Paciente.query.get(id)
    paciente.nombre = request.form['nombre']
    paciente.edad = request.form['edad']
    paciente.direccion = request.form['direccion']
    paciente.telefono = request.form['telefono']
    db.session.commit()
    return redirect('/pacientes')

#ELIMINAR
@paciente_bp.route('/pacientes/eliminar/<int:id>')
def eliminar_paciente(id):
    paciente = Paciente.query.get(id)
    db.session.delete(paciente)
    db.session.commit()
    return redirect('/pacientes')
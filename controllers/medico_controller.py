from flask import Blueprint, render_template, request, redirect
from database import db
from models.medico import Medico

medico_bp = Blueprint('medico', __name__)

#LISTAR MEDICOS
@medico_bp.route('/medicos')
def listar_medicos():
    medicos = Medico.query.all()
    return render_template(
        'medicos/listar.html',
        medicos=medicos
    )

#FORMULARIO
@medico_bp.route('/medicos/nuevo')
def nuevo_medico():
    return render_template(
        'medicos/nuevo.html'
    )

#GUARDAR MEDICO
@medico_bp.route('/medicos/guardar', methods=['POST'])
def guardar_medico():
    nombre = request.form['nombre']
    especialidad = request.form['especialidad']
    telefono = request.form['telefono']
    correo = request.form['correo']
    medico = Medico(
        nombre=nombre,
        especialidad=especialidad,
        telefono=telefono,
        correo=correo
    )
    db.session.add(medico)
    db.session.commit()
    return redirect('/medicos')

#FORMULARIO EDITAR
@medico_bp.route('/medicos/editar/<int:id>')
def editar_medico(id):
    medico = Medico.query.get(id)
    return render_template(
        'medicos/editar.html',
        medico=medico
    )

#ACTUALIZAR MEDICO
@medico_bp.route('/medicos/actualizar/<int:id>', methods=['POST'])
def actualizar_medico(id):
    medico = Medico.query.get(id)
    medico.nombre = request.form['nombre']
    medico.especialidad = request.form['especialidad']
    medico.telefono = request.form['telefono']
    medico.correo = request.form['correo']
    db.session.commit()
    return redirect('/medicos')

# ELIMINAR MEDICO
@medico_bp.route('/medicos/eliminar/<int:id>')
def eliminar_medico(id):
    medico = Medico.query.get(id)
    db.session.delete(medico)
    db.session.commit()
    return redirect('/medicos')
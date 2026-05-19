from flask import Blueprint, render_template, request, redirect
from database import db
from models.consulta import Consulta
from models.medico import Medico
from models.paciente import Paciente

consulta_bp = Blueprint('consulta', __name__)

#LISTAR CONSULTAS
@consulta_bp.route('/consultas')
def listar_consultas():
    consultas = Consulta.query.all()
    return render_template(
        'consultas/listar.html',
        consultas=consultas
    )

#FORMULARIO
@consulta_bp.route('/consultas/nuevo')
def nueva_consulta():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template(
        'consultas/nuevo.html',
        medicos=medicos,
        pacientes=pacientes
    )

#GUARDAR
@consulta_bp.route('/consultas/guardar', methods=['POST'])
def guardar_consulta():
    consulta = Consulta(
        fecha=request.form['fecha'],
        diagnostico=request.form['diagnostico'],
        tratamiento=request.form['tratamiento'],
        id_medico=request.form['id_medico'],
        id_paciente=request.form['id_paciente']
    )
    db.session.add(consulta)
    db.session.commit()
    return redirect('/consultas')

#ELIMINAR
@consulta_bp.route('/consultas/eliminar/<int:id>')
def eliminar_consulta(id):
    consulta = Consulta.query.get(id)
    db.session.delete(consulta)
    db.session.commit()
    return redirect('/consultas')
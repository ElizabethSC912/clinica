from flask import Blueprint, render_template, request, redirect
from database import db
from models.cita import Cita
from models.medico import Medico
from models.paciente import Paciente

cita_bp = Blueprint('cita', __name__)

#LISTAR
@cita_bp.route('/citas')
def listar_citas():
    citas = Cita.query.all()
    return render_template(
        'citas/listar.html',
        citas=citas
    )
    
#FORMULARIO
@cita_bp.route('/citas/nuevo')
def nueva_cita():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template(
        'citas/nuevo.html',
        medicos=medicos,
        pacientes=pacientes
    )
    
#GUARDAR
@cita_bp.route('/citas/guardar', methods=['POST'])
def guardar_cita():
    cita = Cita(
        fecha=request.form['fecha'],
        hora=request.form['hora'],
        motivo=request.form['motivo'],
        paciente=request.form['paciente'],
        medico=request.form['medico']
    )
    db.session.add(cita)
    db.session.commit()
    return redirect('/citas')

#ELIMINAR
@cita_bp.route('/citas/eliminar/<int:id>')
def eliminar_cita(id):
    cita = Cita.query.get(id)
    db.session.delete(cita)
    db.session.commit()
    return redirect('/citas')
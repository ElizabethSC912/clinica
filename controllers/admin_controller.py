from flask import Blueprint, render_template

from models.medico import Medico
from models.paciente import Paciente
from models.consulta import Consulta
from models.cita import Cita

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
def panel_admin():

    total_medicos = Medico.query.count()
    total_pacientes = Paciente.query.count()
    total_consultas = Consulta.query.count()
    total_citas = Cita.query.count()

    return render_template(
        'admin/panel.html',
        total_medicos=total_medicos,
        total_pacientes=total_pacientes,
        total_consultas=total_consultas,
        total_citas=total_citas
    )
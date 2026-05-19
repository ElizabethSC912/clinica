from flask import Flask, render_template

from database import db
import os

from controllers.medico_controller import medico_bp
from controllers.paciente_controller import paciente_bp
from controllers.consulta_controller import consulta_bp
from controllers.cita_controller import cita_bp
from controllers.login_controller import login_bp
from controllers.admin_controller import admin_bp

app = Flask(__name__)

app.config['SECRET_KEY'] = 'clinica123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinica.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(medico_bp)
app.register_blueprint(paciente_bp)
app.register_blueprint(consulta_bp)
app.register_blueprint(cita_bp)
app.register_blueprint(login_bp)
app.register_blueprint(admin_bp)

from models.user import User
from models.medico import Medico
from models.paciente import Paciente
from models.consulta import Consulta
from models.cita import Cita

with app.app_context():
    db.create_all()

@app.route('/')
def inicio():
    return render_template('index.html')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
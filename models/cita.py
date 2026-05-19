from database import db

class Cita(db.Model):

    __tablename__ = 'citas'

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String(50), nullable=False)
    hora = db.Column(db.String(20), nullable=False)
    motivo = db.Column(db.String(200), nullable=False)
    paciente = db.Column(db.String(100), nullable=False)
    medico = db.Column(db.String(100), nullable=False)
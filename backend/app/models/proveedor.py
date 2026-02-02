"""
Modelo de dominio Proveedor - Tier 3: Acceso a Datos
"""
from app.config.database import db

class Proveedor(db.Model):
    """Modelo que representa un proveedor"""
    __tablename__ = 'proveedores'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False)
    contacto = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(100), nullable=True)
    telefono = db.Column(db.String(20), nullable=True)
    direccion = db.Column(db.String(200), nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'contacto': self.contacto,
            'email': self.email,
            'telefono': self.telefono,
            'direccion': self.direccion,
        }

    def __repr__(self):
        return f'<Proveedor {self.nombre}>'

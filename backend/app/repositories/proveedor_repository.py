"""
Repositorio de Proveedor - Tier 3: Acceso a Datos
"""
from app.config.database import db
from app.models.proveedor import Proveedor

class ProveedorRepository:
    @staticmethod
    def get_all():
        return Proveedor.query.all()

    @staticmethod
    def get_by_id(proveedor_id):
        return Proveedor.query.get(proveedor_id)

    @staticmethod
    def create(proveedor_data):
        proveedor = Proveedor(
            nombre=proveedor_data.get('nombre'),
            contacto=proveedor_data.get('contacto'),
            email=proveedor_data.get('email'),
            telefono=proveedor_data.get('telefono'),
            direccion=proveedor_data.get('direccion'),
        )
        db.session.add(proveedor)
        db.session.commit()
        return proveedor

    @staticmethod
    def update(proveedor_id, proveedor_data):
        proveedor = ProveedorRepository.get_by_id(proveedor_id)
        if not proveedor:
            return None

        proveedor.nombre = proveedor_data.get('nombre', proveedor.nombre)
        proveedor.contacto = proveedor_data.get('contacto', proveedor.contacto)
        proveedor.email = proveedor_data.get('email', proveedor.email)
        proveedor.telefono = proveedor_data.get('telefono', proveedor.telefono)
        proveedor.direccion = proveedor_data.get('direccion', proveedor.direccion)

        db.session.commit()
        return proveedor

    @staticmethod
    def delete(proveedor_id):
        proveedor = ProveedorRepository.get_by_id(proveedor_id)
        if not proveedor:
            return False

        db.session.delete(proveedor)
        db.session.commit()
        return True

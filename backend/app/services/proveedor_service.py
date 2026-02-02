from app.repositories.proveedor_repository import ProveedorRepository

class ProveedorService:
    @staticmethod
    def get_all_proveedores():
        return ProveedorRepository.get_all()

    @staticmethod
    def get_proveedor_by_id(proveedor_id):
        return ProveedorRepository.get_by_id(proveedor_id)

    @staticmethod
    def create_proveedor(proveedor_data):
        errors = []
        if not proveedor_data.get('nombre') or len(proveedor_data['nombre'].strip()) == 0:
            errors.append('El nombre es requerido')

        email = proveedor_data.get('email')
        if email and '@' not in email:
            errors.append('El email debe ser válido')

        if errors:
            raise ValueError('; '.join(errors))

        return ProveedorRepository.create(proveedor_data)

    @staticmethod
    def update_proveedor(proveedor_id, proveedor_data):
        proveedor = ProveedorRepository.get_by_id(proveedor_id)
        if not proveedor:
            raise ValueError('Proveedor no encontrado')

        if 'email' in proveedor_data and proveedor_data.get('email'):
            if '@' not in proveedor_data['email']:
                raise ValueError('El email debe ser válido')

        return ProveedorRepository.update(proveedor_id, proveedor_data)

    @staticmethod
    def delete_proveedor(proveedor_id):
        proveedor = ProveedorRepository.get_by_id(proveedor_id)
        if not proveedor:
            raise ValueError('Proveedor no encontrado')

        return ProveedorRepository.delete(proveedor_id)

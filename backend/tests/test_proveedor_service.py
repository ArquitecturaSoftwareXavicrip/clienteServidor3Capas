from app.services.proveedor_service import ProveedorService
from app.repositories.proveedor_repository import ProveedorRepository


def test_service_create_valid(app):
    data = {
        'nombre': 'Proveedor B',
        'email': 'contacto@b.com'
    }
    prov = ProveedorService.create_proveedor(data)
    assert prov.id is not None
    assert prov.nombre == 'Proveedor B'


def test_service_create_invalid_email(app):
    data = {
        'nombre': 'Proveedor C',
        'email': 'invalid-email'
    }
    try:
        ProveedorService.create_proveedor(data)
        # If no exception, fail
        assert False, 'Expected ValueError for invalid email'
    except ValueError as e:
        assert 'email' in str(e).lower()

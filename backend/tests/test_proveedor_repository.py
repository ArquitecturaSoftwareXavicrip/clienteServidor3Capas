from app.repositories.proveedor_repository import ProveedorRepository


def test_proveedor_crud(app):
    # Inicialmente vacío
    all_before = ProveedorRepository.get_all()
    assert isinstance(all_before, list)

    data = {
        'nombre': 'Proveedor A',
        'contacto': 'Juan',
        'email': 'juan@proveedor.com',
        'telefono': '12345',
        'direccion': 'Calle 1',
    }

    prov = ProveedorRepository.create(data)
    assert prov.id is not None
    assert prov.nombre == 'Proveedor A'

    fetched = ProveedorRepository.get_by_id(prov.id)
    assert fetched is not None
    assert fetched.email == 'juan@proveedor.com'

    # Update
    updated = ProveedorRepository.update(prov.id, {'nombre': 'Proveedor A S.A.'})
    assert updated.nombre == 'Proveedor A S.A.'

    # Delete
    result = ProveedorRepository.delete(prov.id)
    assert result is True

    assert ProveedorRepository.get_by_id(prov.id) is None

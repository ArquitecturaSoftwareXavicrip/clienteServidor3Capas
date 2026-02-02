import React, { useState, useEffect } from 'react';
import { proveedoresAPI } from '../services/api';

const ProveedorView = () => {
  const [proveedores, setProveedores] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);
  const [editingId, setEditingId] = useState(null);
  const [formData, setFormData] = useState({
    nombre: '',
    contacto: '',
    email: '',
    telefono: '',
    direccion: '',
  });

  useEffect(() => {
    loadProveedores();
  }, []);

  const loadProveedores = async () => {
    try {
      setLoading(true);
      const response = await proveedoresAPI.getAll();
      setProveedores(response.data);
      setError(null);
    } catch (err) {
      setError(err.response?.data?.error || 'Error al cargar proveedores');
    } finally {
      setLoading(false);
    }
  };

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      setError(null);
      setSuccess(null);

      if (editingId) {
        await proveedoresAPI.update(editingId, formData);
        setSuccess('Proveedor actualizado correctamente');
      } else {
        await proveedoresAPI.create(formData);
        setSuccess('Proveedor creado correctamente');
      }

      resetForm();
      loadProveedores();
    } catch (err) {
      setError(err.response?.data?.error || 'Error al guardar proveedor');
    }
  };

  const handleEdit = (p) => {
    setEditingId(p.id);
    setFormData({
      nombre: p.nombre || '',
      contacto: p.contacto || '',
      email: p.email || '',
      telefono: p.telefono || '',
      direccion: p.direccion || '',
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleDelete = async (id) => {
    if (!window.confirm('¿Está seguro de eliminar este proveedor?')) return;
    try {
      setError(null);
      await proveedoresAPI.delete(id);
      setSuccess('Proveedor eliminado correctamente');
      loadProveedores();
    } catch (err) {
      setError(err.response?.data?.error || 'Error al eliminar proveedor');
    }
  };

  const resetForm = () => {
    setEditingId(null);
    setFormData({ nombre: '', contacto: '', email: '', telefono: '', direccion: '' });
  };

  if (loading) return <div className="loading">Cargando proveedores...</div>;

  return (
    <div className="container">
      <div className="card">
        <h2>{editingId ? 'Editar Proveedor' : 'Nuevo Proveedor'}</h2>
        {error && <div className="error">{error}</div>}
        {success && <div className="success">{success}</div>}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Nombre:</label>
            <input type="text" name="nombre" value={formData.nombre} onChange={handleInputChange} required />
          </div>

          <div className="form-group">
            <label>Contacto:</label>
            <input type="text" name="contacto" value={formData.contacto} onChange={handleInputChange} />
          </div>

          <div className="form-group">
            <label>Email:</label>
            <input type="email" name="email" value={formData.email} onChange={handleInputChange} />
          </div>

          <div className="form-group">
            <label>Teléfono:</label>
            <input type="text" name="telefono" value={formData.telefono} onChange={handleInputChange} />
          </div>

          <div className="form-group">
            <label>Dirección:</label>
            <input type="text" name="direccion" value={formData.direccion} onChange={handleInputChange} />
          </div>

          <div className="button-group">
            <button type="submit" className="btn btn-primary">{editingId ? 'Actualizar' : 'Crear'}</button>
            {editingId && <button type="button" className="btn btn-secondary" onClick={resetForm}>Cancelar</button>}
          </div>
        </form>
      </div>

      <div className="card">
        <h2>Lista de Proveedores</h2>
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Nombre</th>
              <th>Contacto</th>
              <th>Email</th>
              <th>Teléfono</th>
              <th>Dirección</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            {proveedores.length === 0 ? (
              <tr>
                <td colSpan="7" style={{ textAlign: 'center' }}>No hay proveedores registrados</td>
              </tr>
            ) : (
              proveedores.map((p) => (
                <tr key={p.id}>
                  <td>{p.id}</td>
                  <td>{p.nombre}</td>
                  <td>{p.contacto}</td>
                  <td>{p.email}</td>
                  <td>{p.telefono}</td>
                  <td>{p.direccion}</td>
                  <td>
                    <button className="btn btn-edit" onClick={() => handleEdit(p)} style={{ marginRight: '5px' }}>Editar</button>
                    <button className="btn btn-danger" onClick={() => handleDelete(p.id)}>Eliminar</button>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default ProveedorView;

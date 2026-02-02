from flask import Blueprint, request, jsonify
from app.services.proveedor_service import ProveedorService

proveedor_bp = Blueprint('proveedor', __name__, url_prefix='/api/proveedores')

@proveedor_bp.route('', methods=['GET'])
def get_all_proveedores():
    try:
        proveedores = ProveedorService.get_all_proveedores()
        return jsonify([p.to_dict() for p in proveedores]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@proveedor_bp.route('/<int:proveedor_id>', methods=['GET'])
def get_proveedor(proveedor_id):
    try:
        p = ProveedorService.get_proveedor_by_id(proveedor_id)
        if not p:
            return jsonify({'error': 'Proveedor no encontrado'}), 404
        return jsonify(p.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@proveedor_bp.route('', methods=['POST'])
def create_proveedor():
    try:
        data = request.get_json()
        p = ProveedorService.create_proveedor(data)
        return jsonify(p.to_dict()), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@proveedor_bp.route('/<int:proveedor_id>', methods=['PUT'])
def update_proveedor(proveedor_id):
    try:
        data = request.get_json()
        p = ProveedorService.update_proveedor(proveedor_id, data)
        if not p:
            return jsonify({'error': 'Proveedor no encontrado'}), 404
        return jsonify(p.to_dict()), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@proveedor_bp.route('/<int:proveedor_id>', methods=['DELETE'])
def delete_proveedor(proveedor_id):
    try:
        result = ProveedorService.delete_proveedor(proveedor_id)
        if not result:
            return jsonify({'error': 'Proveedor no encontrado'}), 404
        return jsonify({'message': 'Proveedor eliminado correctamente'}), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

"""
Snakes API routes
"""
from flask import Blueprint, request, jsonify
from models.database import get_all_snakes, get_snake_by_id, get_snake_by_name

snakes_bp = Blueprint('snakes', __name__)

@snakes_bp.route('/snakes', methods=['GET'])
def get_snakes():
    """
    Get all snakes in database
    
    Returns:
    {
        "success": true,
        "count": 10,
        "snakes": [...]
    }
    """
    try:
        snakes = get_all_snakes()
        
        # Convert boolean values properly
        formatted_snakes = []
        for snake in snakes:
            formatted_snake = {
                'id': snake['id'],
                'name': snake['name'],
                'scientific_name': snake['scientific_name'],
                'venomous': bool(snake['venomous']),
                'venom_impact': snake['venom_impact'],
                'precautions': snake['precautions'],
                'habitat': snake['habitat'],
                'distribution': snake['distribution']
            }
            formatted_snakes.append(formatted_snake)
        
        return jsonify({
            'success': True,
            'count': len(formatted_snakes),
            'snakes': formatted_snakes
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@snakes_bp.route('/snakes/<int:snake_id>', methods=['GET'])
def get_snake(snake_id):
    """
    Get snake by ID
    
    Returns:
    {
        "success": true,
        "snake": {...}
    }
    """
    try:
        snake = get_snake_by_id(snake_id)
        
        if not snake:
            return jsonify({
                'success': False,
                'error': 'Snake not found'
            }), 404
        
        formatted_snake = {
            'id': snake['id'],
            'name': snake['name'],
            'scientific_name': snake['scientific_name'],
            'venomous': bool(snake['venomous']),
            'venom_impact': snake['venom_impact'],
            'precautions': snake['precautions'],
            'habitat': snake['habitat'],
            'distribution': snake['distribution']
        }
        
        return jsonify({
            'success': True,
            'snake': formatted_snake
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@snakes_bp.route('/snakes/search', methods=['GET'])
def search_snakes():
    """
    Search for snakes by name
    
    Query params:
    - name: search term
    
    Returns:
    {
        "success": true,
        "results": [...]
    }
    """
    try:
        name = request.args.get('name', '').strip()
        
        if not name:
            return jsonify({
                'success': False,
                'error': 'Name parameter is required'
            }), 400
        
        snake = get_snake_by_name(name)
        
        if not snake:
            return jsonify({
                'success': False,
                'error': 'Snake not found'
            }), 404
        
        formatted_snake = {
            'id': snake['id'],
            'name': snake['name'],
            'scientific_name': snake['scientific_name'],
            'venomous': bool(snake['venomous']),
            'venom_impact': snake['venom_impact'],
            'precautions': snake['precautions'],
            'habitat': snake['habitat'],
            'distribution': snake['distribution']
        }
        
        return jsonify({
            'success': True,
            'result': formatted_snake
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500



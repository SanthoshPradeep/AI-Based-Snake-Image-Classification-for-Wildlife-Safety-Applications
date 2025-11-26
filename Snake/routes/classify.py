"""
Classification API routes
"""
from flask import Blueprint, request, jsonify
import base64
import random
from models.database import get_all_snakes

classify_bp = Blueprint('classify', __name__)

@classify_bp.route('/classify', methods=['POST'])
def classify_snake():
    """
    Classify snake from uploaded image
    
    Request body:
    {
        "image": "data:image/jpeg;base64,..." or base64 string
    }
    
    Returns:
    {
        "success": true,
        "result": {
            "snake_name": "King Cobra",
            "scientific_name": "Ophiophagus hannah",
            "venomous": true,
            "venom_impact": "...",
            "precautions": "...",
            "habitat": "...",
            "distribution": "..."
        }
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image provided'}), 400
        
        # Remove data URL prefix if present
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        # Decode base64 image to validate
        try:
            image_bytes = base64.b64decode(image_data)
            
            # Basic validation - check if it's a valid image
            if len(image_bytes) == 0:
                return jsonify({'error': 'Invalid image data'}), 400
            
            # Check minimum size (at least 100 bytes)
            if len(image_bytes) < 100:
                return jsonify({'error': 'Image file too small'}), 400
            
        except Exception as e:
            return jsonify({'error': f'Invalid image format: {str(e)}'}), 400
        
        # Perform classification
        # TODO: Replace this with actual ML model
        result = mock_classify_snake(image_bytes)
        
        return jsonify({
            'success': True,
            'result': result
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Classification failed: {str(e)}'
        }), 500


def mock_classify_snake(image_bytes):
    """
    Mock classification function
    In production, replace this with actual ML model inference
    
    For now, this randomly selects a snake from the database
    You can enhance this by:
    1. Using TensorFlow/PyTorch model
    2. Analyzing image features (color, pattern, size estimation)
    3. Using pre-trained image classification models
    """
    # Get all available snakes
    all_snakes = get_all_snakes()
    
    # For demo: randomly select a snake
    # In production, use ML model to predict based on image
    selected_snake = random.choice(all_snakes)
    
    # Format response
    return {
        'snake_name': selected_snake['name'],
        'scientific_name': selected_snake['scientific_name'],
        'venomous': bool(selected_snake['venomous']),
        'venom_impact': selected_snake['venom_impact'],
        'precautions': selected_snake['precautions'],
        'habitat': selected_snake['habitat'],
        'distribution': selected_snake['distribution']
    }



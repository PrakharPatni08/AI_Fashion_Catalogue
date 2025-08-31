from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os
import traceback

# Add paths and load Python 3.10 configuration
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load Python 3.10 specific configuration
try:
    from config.python310_config import *
except ImportError:
    print("⚠️ Python 3.10 config not found, using defaults")

from models.fashion_model import FashionAIModel
from models.image_processor import ImageProcessor

app = Flask(__name__)
CORS(app)

# Initialize AI model
print("🤖 Initializing Fashion AI Model...")
ai_model = FashionAIModel()
image_processor = ImageProcessor()

# Configuration
BACKGROUND_THEMES = {
    "studio_white": "Studio White",
    "urban_street": "Urban Street", 
    "natural_outdoor": "Natural Outdoor",
    "luxury_interior": "Luxury Interior",
    "minimalist": "Minimalist",
    "vintage": "Vintage"
}

STYLE_TEMPLATES = {
    "classic": "classic fashion catalog style, professional photography",
    "modern": "modern fashion photography, contemporary style",
    "luxury": "luxury brand presentation, high-end fashion",
    "casual": "casual lifestyle photography, everyday wear",
    "editorial": "editorial fashion photography, artistic style"
}

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy", 
        "model_loaded": ai_model.pipeline is not None
    })

@app.route('/api/status')
def status():
    return jsonify({
        "status": "running",
        "message": "Fashion Catalog AI Backend is operational",
        "python_version": sys.version,
        "available_backgrounds": list(BACKGROUND_THEMES.keys())
    })


@app.route('/api/options', methods=['GET'])
def get_options():
    return jsonify({
        "background_themes": BACKGROUND_THEMES,
        "style_templates": STYLE_TEMPLATES
    })

@app.route('/api/process-image', methods=['POST'])
def process_image():
    try:
        data = request.json
        image_data = data.get('image_data')
        
        if not image_data:
            return jsonify({"success": False, "error": "No image data provided"})
        
        result = image_processor.process_uploaded_clothing(image_data)
        
        if 'error' in result:
            return jsonify({
                "success": False,
                "error": result['error']
            })
        
        return jsonify({
            "success": True,
            "dominant_colors": result.get('dominant_colors', []),
            "suggestions": f"Detected clothing item with colors: {', '.join(result.get('dominant_colors', []))}"
        })
        
    except Exception as e:
        print(f"❌ Image processing error: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        })
# ...existing code...

@app.route('/api/generate-mockup', methods=['POST'])
def generate_mockup():
    try:
        data = request.json
        
        # Extract parameters
        clothing_item = data.get('clothing_item', 'fashion item')
        background_theme = data.get('background_theme', 'studio_white')
        style_template = data.get('style_template', 'classic')
        uploaded_image = data.get('uploaded_image', None)
        use_real_ai = data.get('use_real_ai', False)
        
        # Process uploaded image if provided
        if uploaded_image:
            processed = image_processor.process_uploaded_clothing(uploaded_image)
            if 'error' not in processed:
                # Use color names to enhance clothing description (no hex codes)
                color_names = processed.get('dominant_colors', [])
                if color_names:
                    # Add color names as adjectives, not hex codes
                    color_description = ' '.join(color_names)
                    clothing_item = f"{color_description} {clothing_item}"
        
        # Get templates
        style_desc = STYLE_TEMPLATES.get(style_template, STYLE_TEMPLATES['classic'])
        
        # Generate clothing showcase using AI
        result = ai_model.generate_fashion_mockup(
            clothing_item, 
            background_theme, 
            style_desc,
            uploaded_image,
            use_real_ai
        )
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"Server error: {str(e)}"
        }), 500

# ...rest of existing code...
if __name__ == '__main__':
    print("🚀 Starting Fashion Catalog AI Backend...")
    print("📸 Features: Human Model Selection + Background Themes")
    print("🐍 Python 3.10 Compatible")
    print("💡 Server will be available at http://localhost:5000")
    
    # Disable auto-restart to prevent loading issues
    app.run(
        debug=False,  # Changed from True to False
        host='0.0.0.0', 
        port=5000,
        use_reloader=False  # Disable file watching
    )
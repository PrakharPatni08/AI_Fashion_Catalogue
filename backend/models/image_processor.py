from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import cv2

class ImageProcessor:
    @staticmethod
    def process_uploaded_clothing(image_data):
        """Process uploaded clothing item for better AI generation"""
        try:
            # Convert base64 to PIL Image
            import base64
            import io
            
            if image_data.startswith('data:image'):
                image_data = image_data.split(',')[1]
            
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes))
            
            # Enhance image quality
            image = ImageProcessor.enhance_image(image)
            
            # Extract dominant colors for better prompt generation
            color_names = ImageProcessor.extract_color_names(image)  # Changed this
            
            return {
                "processed_image": image,
                "dominant_colors": color_names,  # Now returns color names instead of hex
                "image_size": image.size
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def enhance_image(image):
        """Enhance image quality for better AI processing"""
        # Resize if too large
        max_size = 1024
        if max(image.size) > max_size:
            ratio = max_size / max(image.size)
            new_size = tuple(int(dim * ratio) for dim in image.size)
            image = image.resize(new_size, Image.Resampling.LANCZOS)
        
        # Enhance contrast and sharpness
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(1.1)
        
        enhancer = ImageEnhance.Sharpness(image)
        image = enhancer.enhance(1.1)
        
        return image
    
    @staticmethod
    def extract_color_names(image):
        """Extract dominant color names (not hex codes) from clothing item"""
        try:
            # Convert to RGB if needed
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize for faster processing
            small_image = image.resize((100, 100))
            
            # Convert to numpy array
            img_array = np.array(small_image)
            
            # Reshape to list of pixels
            pixels = img_array.reshape(-1, 3)
            
            # Get dominant colors
            unique_colors, counts = np.unique(pixels, axis=0, return_counts=True)
            
            # Sort by frequency
            sorted_indices = np.argsort(counts)[::-1]
            dominant_colors = unique_colors[sorted_indices]
            
            # Convert RGB to color names
            color_names = []
            for color in dominant_colors[:3]:  # Top 3 colors
                color_name = ImageProcessor.rgb_to_color_name(color)
                if color_name and color_name not in color_names:
                    color_names.append(color_name)
            
            return color_names[:2]  # Return max 2 color names
            
        except Exception as e:
            return ["neutral toned"]  # Default safe description
    
    @staticmethod
    def rgb_to_color_name(rgb):
        """Convert RGB values to readable color names"""
        r, g, b = rgb
        
        # Define color ranges
        color_ranges = {
            'black': [(0, 50), (0, 50), (0, 50)],
            'white': [(200, 255), (200, 255), (200, 255)],
            'gray': [(80, 180), (80, 180), (80, 180)],
            'red': [(150, 255), (0, 100), (0, 100)],
            'blue': [(0, 100), (0, 150), (150, 255)],
            'green': [(0, 150), (100, 255), (0, 150)],
            'yellow': [(200, 255), (200, 255), (0, 150)],
            'orange': [(200, 255), (100, 200), (0, 100)],
            'purple': [(100, 200), (0, 100), (150, 255)],
            'pink': [(200, 255), (150, 220), (150, 220)],
            'brown': [(100, 160), (50, 120), (20, 80)],
            'navy': [(0, 80), (0, 80), (80, 150)],
            'beige': [(200, 255), (180, 230), (150, 200)],
        }
        
        # Check which color range the RGB falls into
        for color_name, ((r_min, r_max), (g_min, g_max), (b_min, b_max)) in color_ranges.items():
            if r_min <= r <= r_max and g_min <= g <= g_max and b_min <= b <= b_max:
                return color_name
        
        # If no match, determine based on dominant channel
        if max(r, g, b) < 80:
            return 'dark'
        elif min(r, g, b) > 180:
            return 'light'
        elif r > g and r > b:
            return 'reddish'
        elif g > r and g > b:
            return 'greenish'
        elif b > r and b > g:
            return 'bluish'
        else:
            return 'neutral'
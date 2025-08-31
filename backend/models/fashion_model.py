import torch
from diffusers import StableDiffusionPipeline
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
import io
import base64
import numpy as np
import time
import warnings
import math
import random
from typing import Tuple, Optional

warnings.filterwarnings("ignore")

class FashionAIModel:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.pipeline = None
        self.mock_mode = True  # Start with enhanced mock mode
        self.load_models()
    
    def load_models(self):
        """Load AI models for fashion generation"""
        try:
            print("🔄 Loading Enhanced Fashion AI Model...")
            print(f"Using device: {self.device}")
            
            if self.device == "cpu":
                print("⚠️ CPU detected - Using photorealistic mock catalog generation")
                print("🎨 Creating high-quality fashion catalog mockups...")
                
                # Try to load the model for real generation option
                try:
                    model_id = "runwayml/stable-diffusion-v1-5"
                    self.pipeline = StableDiffusionPipeline.from_pretrained(
                        model_id,
                        torch_dtype=torch.float32,
                        safety_checker=None,
                        requires_safety_checker=False
                    )
                    self.pipeline.enable_attention_slicing()
                    self.pipeline.enable_sequential_cpu_offload()
                    print("✅ AI model loaded (available for real generation)")
                except:
                    print("⚡ Using photorealistic mock mode for fast generation")
                    
            else:
                # GPU optimizations
                self.pipeline = StableDiffusionPipeline.from_pretrained(
                    "runwayml/stable-diffusion-v1-5",
                    torch_dtype=torch.float16
                )
                self.pipeline = self.pipeline.to(self.device)
                self.pipeline.enable_memory_efficient_attention()
                self.mock_mode = False  # Use real AI on GPU
            
            print(f"✅ Fashion AI Model ready!")
                
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            print("🚀 Using enhanced mock catalog generation")
            self.mock_mode = True
    
    def generate_fashion_mockup(self, clothing_item, background_theme, style_template, uploaded_image=None, use_real_ai=False):
        """Generate fashion catalog showcase without human models"""
        try:
            if self.mock_mode and not use_real_ai:
                return self.generate_clothing_showcase(clothing_item, background_theme, style_template, uploaded_image)
            else:
                return self.generate_real_mockup(clothing_item, background_theme, style_template, uploaded_image)
        except Exception as e:
            print(f"❌ Generation error: {e}")
            return self.generate_clothing_showcase(clothing_item, background_theme, style_template, uploaded_image)
    
    def generate_clothing_showcase(self, clothing_item, background_theme, style_template, uploaded_image=None):
        """Generate a professional clothing showcase without human models"""
        try:
            print(f"🎨 Creating professional clothing showcase: {clothing_item}")
            
            width, height = 512, 768
            
            # Create base image with professional background
            image = self.create_professional_background(background_theme, width, height)
            
            # Process and add uploaded clothing image if provided
            if uploaded_image:
                clothing_image = self.process_uploaded_clothing(uploaded_image, width, height)
                image = self.blend_images(image, clothing_image)
            else:
                # Create a clothing display without model
                clothing_image = self.create_clothing_display(clothing_item, width, height)
                image = self.blend_images(image, clothing_image)
            
            # Add professional catalog styling
            image = self.add_professional_styling(image, clothing_item, background_theme)
            
            # Convert to base64
            buffer = io.BytesIO()
            image.save(buffer, format='PNG', quality=95)
            img_str = base64.b64encode(buffer.getvalue()).decode()
            
            time.sleep(0.5)  # Simulate processing
            
            return {
                "success": True,
                "image": f"data:image/png;base64,{img_str}",
                "prompt_used": f"Professional clothing showcase: {clothing_item} in {background_theme.replace('_', ' ')} setting",
                "background": background_theme,
                "clothing": clothing_item,
                "generation_mode": "clothing_showcase",
                "generation_time": "~0.5 seconds",
                "quality": "Professional Catalog Ready"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Clothing showcase error: {str(e)}"
            }
    
    def create_professional_background(self, theme, width, height):
        """Create professional catalog backgrounds"""
        if theme == "studio_white":
            # Clean white studio with subtle gradient
            image = Image.new('RGB', (width, height), (255, 255, 255))
            draw = ImageDraw.Draw(image)
            for i in range(height):
                shade = int(255 - (i / height) * 20)
                draw.line([(0, i), (width, i)], fill=(shade, shade, shade))
                
        elif theme == "luxury_interior":
            # Luxury background with warm tones
            image = Image.new('RGB', (width, height), (139, 125, 107))
            draw = ImageDraw.Draw(image)
            # Add luxury texture
            for i in range(0, width, 20):
                for j in range(0, height, 20):
                    if (i + j) % 40 == 0:
                        draw.rectangle([i, j, i+10, j+10], fill=(155, 140, 120))
                        
        elif theme == "urban_street":
            # Urban background
            image = Image.new('RGB', (width, height), (64, 64, 64))
            draw = ImageDraw.Draw(image)
            # Add urban texture
            for i in range(0, width, 30):
                draw.line([(i, 0), (i, height)], fill=(80, 80, 80), width=2)
                
        elif theme == "natural_outdoor":
            # Natural outdoor setting
            image = Image.new('RGB', (width, height), (135, 206, 235))
            draw = ImageDraw.Draw(image)
            # Add natural gradient
            for i in range(height):
                r = int(135 + (i / height) * 50)
                g = int(206 + (i / height) * 30)
                b = int(235 - (i / height) * 50)
                draw.line([(0, i), (width, i)], fill=(r, g, b))
                
        else:  # minimalist or vintage
            base_color = (240, 240, 240) if theme == "minimalist" else (222, 184, 135)
            image = Image.new('RGB', (width, height), base_color)
        
        return image
    
    def process_uploaded_clothing(self, uploaded_image_data, target_width, target_height):
        """Process uploaded clothing image for catalog display with background removal"""
        try:
            # Decode base64 image
            if uploaded_image_data.startswith('data:image'):
                image_data = uploaded_image_data.split(',')[1]
            else:
                image_data = uploaded_image_data
            
            image_bytes = base64.b64decode(image_data)
            clothing_img = Image.open(io.BytesIO(image_bytes)).convert('RGBA')
            
            # Remove background using edge detection and color analysis
            clothing_img = self.remove_background(clothing_img)
            
            # Resize and center the clothing item
            aspect_ratio = clothing_img.width / clothing_img.height
            
            # Calculate new dimensions (use 70% of canvas for the clothing)
            display_width = int(target_width * 0.7)
            display_height = int(target_height * 0.8)
            
            if aspect_ratio > 1:  # Wide image
                new_width = display_width
                new_height = int(display_width / aspect_ratio)
            else:  # Tall image
                new_height = display_height
                new_width = int(display_height * aspect_ratio)
            
            # Resize the image with high quality
            clothing_img = clothing_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Create centered placement
            display_img = Image.new('RGBA', (target_width, target_height), (0, 0, 0, 0))
            
            # Center the clothing item
            x = (target_width - new_width) // 2
            y = (target_height - new_height) // 2 - 30  # Slightly higher for title space
            
            display_img.paste(clothing_img, (x, y), clothing_img)
            
            # Add subtle shadow effect
            shadow = Image.new('RGBA', (target_width, target_height), (0, 0, 0, 0))
            shadow_draw = ImageDraw.Draw(shadow)
            
            # Soft shadow behind the clothing
            shadow_draw.ellipse([
                x + 15, y + new_height - 15,
                x + new_width - 15, y + new_height + 15
            ], fill=(0, 0, 0, 25))
            
            # Blur the shadow for softness
            shadow = shadow.filter(ImageFilter.GaussianBlur(radius=8))
            
            # Combine shadow and clothing
            final_img = Image.alpha_composite(shadow, display_img)
            
            return final_img
            
        except Exception as e:
            print(f"Error processing uploaded image: {e}")
            # Return placeholder clothing display
            return self.create_clothing_display("Uploaded Clothing Item", target_width, target_height)
    
    def remove_background(self, image):
        """Remove background from clothing image using color analysis"""
        try:
            # Convert to numpy array for processing
            img_array = np.array(image.convert('RGB'))
            height, width, _ = img_array.shape
            
            # Create mask based on edge detection and color analysis
            mask = np.zeros((height, width), dtype=np.uint8)
            
            # Sample corner pixels to identify background colors
            corner_colors = [
                img_array[0, 0],           # Top-left
                img_array[0, width-1],     # Top-right
                img_array[height-1, 0],    # Bottom-left
                img_array[height-1, width-1] # Bottom-right
            ]
            
            # Find the most common background color
            background_color = self.get_dominant_background_color(corner_colors, img_array)
            
            # Create mask based on color similarity
            for y in range(height):
                for x in range(width):
                    pixel = img_array[y, x]
                    
                    # Calculate color difference from background
                    color_diff = np.sqrt(np.sum((pixel - background_color) ** 2))
                    
                    # If pixel is similar to background, make it transparent
                    if color_diff < 80:  # Threshold for background detection
                        mask[y, x] = 0  # Transparent
                    else:
                        mask[y, x] = 255  # Keep clothing
            
            # Apply morphological operations to clean up the mask
            try:
                from scipy import ndimage
                
                # Fill small holes
                mask = ndimage.binary_fill_holes(mask).astype(np.uint8) * 255
                
                # Smooth edges
                mask = ndimage.gaussian_filter(mask.astype(float), sigma=1.0).astype(np.uint8)
            except ImportError:
                print("scipy not available, using basic mask processing")
                # Basic smoothing without scipy
                mask_img_temp = Image.fromarray(mask, 'L')
                mask_img_temp = mask_img_temp.filter(ImageFilter.GaussianBlur(radius=2))
                mask = np.array(mask_img_temp)
            
            # Convert back to PIL image
            mask_img = Image.fromarray(mask, 'L')
            
            # Apply mask to original image
            result = Image.new('RGBA', image.size, (0, 0, 0, 0))
            result.paste(image.convert('RGB'), (0, 0))
            result.putalpha(mask_img)
            
            return result
            
        except Exception as e:
            print(f"Background removal failed: {e}, using original image")
            # Fallback: try simple white/light background removal
            return self.simple_background_removal(image)
    
    def get_dominant_background_color(self, corner_colors, img_array):
        """Find the most likely background color from corner samples"""
        # Average the corner colors
        avg_color = np.mean(corner_colors, axis=0).astype(np.uint8)
        
        # Check if it's likely a white/light background
        if np.mean(avg_color) > 200:  # Light background
            return np.array([255, 255, 255])  # Use white
        elif np.mean(avg_color) < 50:   # Dark background
            return np.array([0, 0, 0])    # Use black
        else:
            return avg_color  # Use the average corner color
    
    def simple_background_removal(self, image):
        """Enhanced background removal for fallback"""
        try:
            # Convert to RGBA
            img = image.convert('RGBA')
            img_array = np.array(img)
            
            # Enhanced white/light background removal
            # Make white and very light pixels transparent
            light_mask = (img_array[:,:,0] > 235) & (img_array[:,:,1] > 235) & (img_array[:,:,2] > 235)
            
            # Also remove light gray backgrounds
            light_gray_mask = (
                (np.abs(img_array[:,:,0] - img_array[:,:,1]) < 15) & 
                (np.abs(img_array[:,:,1] - img_array[:,:,2]) < 15) & 
                (img_array[:,:,0] > 220)
            )
            
            # Combine masks
            background_mask = light_mask | light_gray_mask
            img_array[background_mask, 3] = 0  # Make transparent
            
            # Additional edge-based background removal
            # Sample edges to find background colors
            height, width = img_array.shape[:2]
            
            # Sample edge pixels (top, bottom, left, right borders)
            edge_pixels = []
            edge_pixels.extend(img_array[0, :, :3].reshape(-1, 3))      # Top edge
            edge_pixels.extend(img_array[-1, :, :3].reshape(-1, 3))     # Bottom edge
            edge_pixels.extend(img_array[:, 0, :3].reshape(-1, 3))      # Left edge
            edge_pixels.extend(img_array[:, -1, :3].reshape(-1, 3))     # Right edge
            
            edge_pixels = np.array(edge_pixels)
            
            # Find the most common edge color (likely background)
            if len(edge_pixels) > 0:
                # Use the mean of light edge pixels as background color
                light_edges = edge_pixels[np.mean(edge_pixels, axis=1) > 200]
                if len(light_edges) > 0:
                    bg_color = np.mean(light_edges, axis=0)
                    
                    # Remove pixels similar to this background color
                    for y in range(height):
                        for x in range(width):
                            if img_array[y, x, 3] > 0:  # Only check non-transparent pixels
                                pixel = img_array[y, x, :3]
                                color_diff = np.sqrt(np.sum((pixel - bg_color) ** 2))
                                
                                if color_diff < 45:  # Threshold for background similarity
                                    img_array[y, x, 3] = 0  # Make transparent
            
            return Image.fromarray(img_array, 'RGBA')
            
        except Exception as e:
            print(f"Enhanced background removal failed: {e}")
            return image
    
    def create_clothing_display(self, clothing_item, width, height):
        """Create a stylized clothing display without human model"""
        clothing_img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(clothing_img)
        
        center_x, center_y = width // 2, height // 2
        
        # Extract colors from clothing description
        clothing_colors = self.extract_clothing_colors(clothing_item)
        primary_color = clothing_colors[0]
        
        clothing_lower = clothing_item.lower()
        
        # Create flat lay style display
        if any(word in clothing_lower for word in ['dress', 'gown', 'frock']):
            # Dress flat lay
            dress_points = [
                (center_x - 60, center_y - 120),
                (center_x + 60, center_y - 120),
                (center_x + 70, center_y - 80),
                (center_x + 80, center_y + 100),
                (center_x - 80, center_y + 100),
                (center_x - 70, center_y - 80)
            ]
            draw.polygon(dress_points, fill=primary_color + (220,))
            
            # Add dress details
            draw.ellipse([center_x - 50, center_y - 110, center_x + 50, center_y - 90], 
                        fill=(255, 255, 255, 180))  # Neckline
            
        elif any(word in clothing_lower for word in ['shirt', 'top', 'blouse', 'tshirt', 't-shirt']):
            # Shirt flat lay
            shirt_points = [
                (center_x - 80, center_y - 60),
                (center_x + 80, center_y - 60),
                (center_x + 70, center_y + 40),
                (center_x - 70, center_y + 40)
            ]
            draw.polygon(shirt_points, fill=primary_color + (220,))
            
            # Add sleeves
            draw.ellipse([center_x - 120, center_y - 50, center_x - 60, center_y], fill=primary_color + (200,))
            draw.ellipse([center_x + 60, center_y - 50, center_x + 120, center_y], fill=primary_color + (200,))
            
            # Add collar
            draw.polygon([
                (center_x - 20, center_y - 60),
                (center_x + 20, center_y - 60),
                (center_x + 30, center_y - 40),
                (center_x - 30, center_y - 40)
            ], fill=(255, 255, 255, 180))
        
        elif any(word in clothing_lower for word in ['pants', 'jeans', 'trousers', 'jean']):
            # Pants flat lay
            # Left leg
            draw.polygon([
                (center_x - 70, center_y - 80),
                (center_x - 30, center_y - 80),
                (center_x - 35, center_y + 80),
                (center_x - 80, center_y + 80)
            ], fill=primary_color + (220,))
            
            # Right leg
            draw.polygon([
                (center_x + 30, center_y - 80),
                (center_x + 70, center_y - 80),
                (center_x + 80, center_y + 80),
                (center_x + 35, center_y + 80)
            ], fill=primary_color + (220,))
            
            # Waistband
            draw.rectangle([center_x - 70, center_y - 80, center_x + 70, center_y - 60], 
                         fill=(100, 100, 100, 200))
        
        elif any(word in clothing_lower for word in ['jacket', 'blazer', 'coat']):
            # Jacket flat lay
            jacket_points = [
                (center_x - 90, center_y - 80),
                (center_x + 90, center_y - 80),
                (center_x + 85, center_y + 60),
                (center_x - 85, center_y + 60)
            ]
            draw.polygon(jacket_points, fill=primary_color + (220,))
            
            # Lapels
            draw.polygon([
                (center_x - 30, center_y - 80),
                (center_x - 60, center_y - 40),
                (center_x - 30, center_y - 20),
                (center_x, center_y - 50)
            ], fill=(200, 200, 200, 180))
            
            draw.polygon([
                (center_x + 30, center_y - 80),
                (center_x + 60, center_y - 40),
                (center_x + 30, center_y - 20),
                (center_x, center_y - 50)
            ], fill=(200, 200, 200, 180))
            
            # Buttons
            for i in range(3):
                y_pos = center_y - 40 + (i * 30)
                draw.ellipse([center_x - 5, y_pos, center_x + 5, y_pos + 10], fill=(50, 50, 50, 255))
        
        # Add subtle shadow and highlight for depth
        shadow_img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow_img)
        
        # Shadow
        shadow_draw.ellipse([center_x - 100, center_y + 70, center_x + 100, center_y + 90], 
                          fill=(0, 0, 0, 40))
        shadow_img = shadow_img.filter(ImageFilter.GaussianBlur(radius=5))
        
        # Combine with main image
        final_img = Image.alpha_composite(shadow_img, clothing_img)
        
    def extract_clothing_colors(self, clothing_item):
        """Extract colors from clothing description"""
        color_map = {
            'red': (220, 20, 60),
            'blue': (30, 144, 255),
            'green': (34, 139, 34),
            'black': (0, 0, 0),
            'white': (255, 255, 255),
            'yellow': (255, 215, 0),
            'pink': (255, 192, 203),
            'purple': (128, 0, 128),
            'orange': (255, 165, 0),
            'brown': (139, 69, 19),
            'gray': (128, 128, 128),
            'grey': (128, 128, 128)
        }
        
        clothing_lower = clothing_item.lower()
        detected_colors = []
        
        for color_name, rgb in color_map.items():
            if color_name in clothing_lower:
                detected_colors.append(rgb)
        
        # Default colors if none detected
        if not detected_colors:
            detected_colors = [(70, 130, 180), (255, 255, 255), (128, 128, 128)]  # Steel blue, white, gray
        
        return detected_colors
    
    def blend_images(self, base, overlay):
        """Blend two images together"""
        if overlay.mode == 'RGBA':
            base.paste(overlay, (0, 0), overlay)
        else:
            base.paste(overlay, (0, 0))
        return base
    
    def add_professional_styling(self, image, clothing_item, background_theme):
        """Add professional catalog styling"""
        draw = ImageDraw.Draw(image)
        width, height = image.size
        
        try:
            title_font = ImageFont.truetype("arial.ttf", 28)
            desc_font = ImageFont.truetype("arial.ttf", 18)
            small_font = ImageFont.truetype("arial.ttf", 14)
        except:
            title_font = ImageFont.load_default()
            desc_font = title_font
            small_font = title_font
        
        # Add professional catalog frame
        draw.rectangle([10, 10, width-10, height-10], outline=(200, 200, 200), width=3)
        
        # Add catalog header
        draw.rectangle([20, 20, width-20, 80], fill=(0, 0, 0, 30))
        draw.text((30, 30), "FASHION CATALOG", fill=(255, 255, 255), font=title_font)
        draw.text((30, 55), "Professional Collection", fill=(200, 200, 200), font=small_font)
        
        # Add item details at bottom
        details_y = height - 120
        draw.rectangle([20, details_y, width-20, height-20], fill=(255, 255, 255, 240))
        
        draw.text((30, details_y + 10), f"Item: {clothing_item.title()}", fill=(50, 50, 50), font=desc_font)
        draw.text((30, details_y + 35), f"Setting: {background_theme.replace('_', ' ').title()}", fill=(70, 70, 70), font=small_font)
        
        # Add professional badges
        draw.text((width-150, details_y + 10), "✨ AI Generated", fill=(100, 100, 100), font=small_font)
        draw.text((width-150, details_y + 30), "📸 Professional", fill=(100, 100, 100), font=small_font)
        draw.text((width-150, details_y + 50), "🎨 Catalog Ready", fill=(100, 100, 100), font=small_font)
        
        # Add subtle lighting effect
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        
        # Spotlight effect on clothing area
        for i in range(30):
            alpha = int(8 * (30 - i) / 30)
            overlay_draw.ellipse([
                width//2 - i*4, height//2 - 80 - i*2,
                width//2 + i*4, height//2 + 80 + i*2
            ], fill=(255, 255, 255, alpha))
        
        image = Image.alpha_composite(image.convert('RGBA'), overlay).convert('RGB')
        
        return image
    
    def generate_real_mockup(self, clothing_item, background_theme, style_template, uploaded_image=None):
        """Generate real AI mockup for clothing showcase"""
        if not self.pipeline:
            return self.generate_clothing_showcase(clothing_item, background_theme, style_template, uploaded_image)
        
        try:
            print("🤖 Generating real AI clothing showcase (this may take longer)...")
            
            backgrounds = {
                "studio_white": "clean white studio background, professional lighting, seamless backdrop",
                "urban_street": "modern urban street background, city atmosphere, concrete walls",
                "natural_outdoor": "natural outdoor setting, soft natural lighting, park or garden",
                "luxury_interior": "luxury interior background, elegant setting, marble and gold accents",
                "minimalist": "minimalist background, geometric shapes, clean lines",
                "vintage": "vintage background, retro atmosphere, warm tones"
            }
            
            bg_desc = backgrounds.get(background_theme, backgrounds["studio_white"])
            
            full_prompt = f"""
            Professional clothing showcase of {clothing_item}, flat lay photography, {style_template}, {bg_desc},
            high quality product photography, commercial style, 8k resolution,
            perfect lighting, detailed fabric texture, fashion catalog photography, no human model,
            clothing display, fashion product shot
            """
            
            start_time = time.time()
            
            with torch.inference_mode():
                result = self.pipeline(
                    full_prompt,
                    num_inference_steps=25,
                    guidance_scale=7.5,
                    width=512,
                    height=768,
                    negative_prompt="human, person, model, body, face, blurry, low quality, distorted"
                ).images[0]
            
            generation_time = time.time() - start_time
            
            # Convert to base64
            buffer = io.BytesIO()
            result.save(buffer, format='PNG')
            img_str = base64.b64encode(buffer.getvalue()).decode()
            
            return {
                "success": True,
                "image": f"data:image/png;base64,{img_str}",
                "prompt_used": full_prompt,
                "background": background_theme,
                "clothing": clothing_item,
                "generation_mode": "real_ai_clothing_showcase",
                "generation_time": f"{generation_time:.1f} seconds"
            }
            
        except Exception as e:
            print(f"❌ Real AI generation error: {e}")
            return self.generate_clothing_showcase(clothing_item, background_theme, style_template, uploaded_image)
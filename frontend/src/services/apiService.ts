const API_BASE_URL = 'http://localhost:5000/api';

export interface GenerationOptions {
  clothing_item: string;
  background_theme: string;
  style_template: string;
  uploaded_image?: string;
  use_real_ai?: boolean;
}

export interface GenerationResult {
  success: boolean;
  image?: string;
  prompt_used?: string;
  background?: string;
  clothing?: string;
  generation_mode?: string;
  generation_time?: string;
  quality?: string;
  error?: string;
}

export interface HealthResponse {
  status: string;
  model_loaded?: boolean;
  available_models?: string[];
  available_backgrounds?: string[];
}

export interface OptionsResponse {
  background_themes: Record<string, string>;
  style_templates: Record<string, string>;
}

export const apiService = {
  async generateMockup(options: GenerationOptions): Promise<GenerationResult> {
    try {
      const response = await fetch(`${API_BASE_URL}/generate-mockup`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(options)
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status} ${response.statusText}`);
      }

      const result = await response.json();
      return result;
    } catch (error) {
      console.error('Generate mockup failed:', error);
      throw error;
    }
  },

  async getAvailableOptions(): Promise<OptionsResponse> {
    try {
      const response = await fetch(`${API_BASE_URL}/options`);
      
      if (!response.ok) {
        throw new Error(`API Error: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('Failed to fetch options:', error);
      
      // Return default options if API fails
      return {
        background_themes: {
          "studio_white": "Studio White",
          "urban_street": "Urban Street",
          "natural_outdoor": "Natural Outdoor",
          "luxury_interior": "Luxury Interior",
          "minimalist": "Minimalist",
          "vintage": "Vintage"
        },
        style_templates: {
          "classic": "Classic Fashion",
          "modern": "Modern Style",
          "luxury": "Luxury Brand",
          "casual": "Casual Lifestyle",
          "editorial": "Editorial Style"
        }
      };
    }
  },

  async healthCheck(): Promise<HealthResponse> {
    try {
      const response = await fetch(`${API_BASE_URL}/health`);
      return await response.json();
    } catch (error) {
      console.error('Health check failed:', error);
      return { status: 'offline' };
    }
  },

  async processImage(imageData: string): Promise<any> {
    try {
      const response = await fetch(`${API_BASE_URL}/process-image`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ image_data: imageData })
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('Image processing failed:', error);
      throw error;
    }
  }
};
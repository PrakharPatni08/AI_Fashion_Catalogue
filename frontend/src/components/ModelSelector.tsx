import React, { useState, useEffect } from 'react';
import { GenerationOptions } from '../services/apiService';
import { apiService } from '../services/apiService';
import './FashionCatalog.css';

interface ClothingShowcaseProps {
  onGenerate: (options: GenerationOptions) => void;
  isGenerating: boolean;
  uploadedImage: string | null;
  onImageUpload: (imageData: string) => void;
}

interface OptionsData {
  background_themes: Record<string, string>;
  style_templates: Record<string, string>;
}

const ClothingShowcase: React.FC<ClothingShowcaseProps> = ({
  onGenerate,
  isGenerating,
  uploadedImage,
  onImageUpload
}) => {
  const [clothingItem, setClothingItem] = useState('');
  const [backgroundTheme, setBackgroundTheme] = useState('studio_white');
  const [styleTemplate, setStyleTemplate] = useState('classic');
  const [useRealAI, setUseRealAI] = useState(false);
  const [options, setOptions] = useState<OptionsData | null>(null);
  const [imagePreview, setImagePreview] = useState<string | null>(null);

  useEffect(() => {
    loadOptions();
  }, []);

  const loadOptions = async () => {
    try {
      const data = await apiService.getAvailableOptions();
      setOptions(data);
    } catch (error) {
      console.error('Failed to load options:', error);
    }
  };

  const handleImageUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        const result = e.target?.result as string;
        setImagePreview(result);
        onImageUpload(result);
        
        // Try to extract clothing type from filename
        const filename = file.name.toLowerCase();
        if (filename.includes('dress')) setClothingItem('elegant dress');
        else if (filename.includes('shirt')) setClothingItem('stylish shirt');
        else if (filename.includes('jean')) setClothingItem('denim jeans');
        else if (filename.includes('pant')) setClothingItem('classic pants');
      };
      reader.readAsDataURL(file);
    }
  };

  const handleGenerate = () => {
    if (!clothingItem.trim()) {
      alert('Please describe the clothing item');
      return;
    }

    const generationOptions: GenerationOptions = {
      clothing_item: clothingItem,
      background_theme: backgroundTheme,
      style_template: styleTemplate,
      uploaded_image: uploadedImage || undefined,
      use_real_ai: useRealAI
    };

    onGenerate(generationOptions);
  };

  if (!options) {
    return (
      <div className="model-selector loading">
        <div className="loading-spinner"></div>
        <p>Loading options...</p>
      </div>
    );
  }

  return (
    <div className="model-selector">
      <h2>👗 Create Your Clothing Showcase</h2>

      {/* Image Upload Section */}
      <div className="upload-section">
        <h3>📸 Upload Clothing Item (Optional)</h3>
        <input
          type="file"
          accept="image/*"
          onChange={handleImageUpload}
          className="file-input"
          id="image-upload"
        />
        <label htmlFor="image-upload" className="upload-label">
          {imagePreview ? '📷 Change Image' : '📁 Choose Image'}
        </label>
        
        {imagePreview && (
          <div className="image-preview">
            <img src={imagePreview} alt="Uploaded clothing" />
          </div>
        )}
      </div>

      {/* Clothing Description */}
      <div className="input-group">
        <h3>👔 Describe the Clothing Item</h3>
        <input
          type="text"
          value={clothingItem}
          onChange={(e) => setClothingItem(e.target.value)}
          placeholder="e.g., red evening dress, blue denim jeans, white cotton shirt..."
          className="text-input"
        />
        <div className="suggestions">
          <button onClick={() => setClothingItem('elegant red evening dress')}>
            👗 Evening Dress
          </button>
          <button onClick={() => setClothingItem('casual blue denim jeans')}>
            👖 Denim Jeans
          </button>
          <button onClick={() => setClothingItem('professional white shirt')}>
            👔 Business Shirt
          </button>
          <button onClick={() => setClothingItem('stylish black leather jacket')}>
            🧥 Leather Jacket
          </button>
        </div>
      </div>

      {/* Background Theme Selection */}
      <div className="input-group">
        <h3>🎭 Select Background Theme</h3>
        <div className="theme-grid">
          {Object.entries(options.background_themes).map(([key, label]) => (
            <div
              key={key}
              className={`theme-option ${backgroundTheme === key ? 'selected' : ''}`}
              onClick={() => setBackgroundTheme(key)}
            >
              <div className="theme-preview" data-theme={key}></div>
              <span>{label}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Style Template Selection */}
      <div className="input-group">
        <h3>📷 Photography Style</h3>
        <select
          value={styleTemplate}
          onChange={(e) => setStyleTemplate(e.target.value)}
          className="style-select"
        >
          {Object.entries(options.style_templates).map(([key, label]) => (
            <option key={key} value={key}>{label}</option>
          ))}
        </select>
      </div>

      {/* AI Generation Options */}
      <div className="input-group">
        <h3>🤖 AI Generation Mode</h3>
        <div className="ai-mode-options">
          <label className={`ai-option ${!useRealAI ? 'selected' : ''}`}>
            <input
              type="radio"
              checked={!useRealAI}
              onChange={() => setUseRealAI(false)}
            />
            <div className="option-content">
              <strong>⚡ Fast Catalog Mode</strong>
              <span>~1 second, professional catalog mockups</span>
            </div>
          </label>
          
          <label className={`ai-option ${useRealAI ? 'selected' : ''}`}>
            <input
              type="radio"
              checked={useRealAI}
              onChange={() => setUseRealAI(true)}
            />
            <div className="option-content">
              <strong>🎨 Real AI Generation</strong>
              <span>~30 seconds, photorealistic results</span>
            </div>
          </label>
        </div>
      </div>

      {/* Generate Button */}
      <div className="generate-section">
        <button
          onClick={handleGenerate}
          disabled={isGenerating || !clothingItem.trim()}
          className="generate-button"
        >
          {isGenerating ? (
            <>
              <div className="spinner"></div>
              {useRealAI ? '🤖 AI Generating...' : '⚡ Creating Catalog...'}
            </>
          ) : (
            <>
              ✨ Generate Fashion Mockup
            </>
          )}
        </button>
      </div>
    </div>
  );
};

export default ClothingShowcase;
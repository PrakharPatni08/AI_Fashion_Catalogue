import React, { useState } from 'react';
import ClothingShowcase from './components/ModelSelector';
import ResultDisplay from './components/ResultDisplay';
import { apiService, GenerationOptions, GenerationResult } from './services/apiService';
import './App.css';

function App() {
  const [uploadedImage, setUploadedImage] = useState<string | null>(null);
  const [generationResult, setGenerationResult] = useState<GenerationResult | null>(null);
  const [isGenerating, setIsGenerating] = useState(false);

  const handleGenerate = async (options: GenerationOptions) => {
    setIsGenerating(true);
    setGenerationResult(null);

    try {
      const result = await apiService.generateMockup(options);
      setGenerationResult(result);
    } catch (error) {
      setGenerationResult({
        success: false,
        error: 'Failed to generate mockup. Please try again.'
      });
    } finally {
      setIsGenerating(false);
    }
  };

  const handleDownload = () => {
    if (generationResult?.image) {
      const link = document.createElement('a');
      link.href = generationResult.image;
      link.download = `ai-fashion-mockup-${Date.now()}.png`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }
  };

  const handleRegenerate = () => {
    if (generationResult) {
      // Re-use last options for regeneration
      const lastOptions: GenerationOptions = {
        clothing_item: generationResult.clothing || '',
        background_theme: generationResult.background || 'studio_white',
        style_template: 'classic',
        uploaded_image: uploadedImage || undefined
      };
      handleGenerate(lastOptions);
    }
  };

  const handleImageUpload = (imageData: string) => {
    setUploadedImage(imageData);
    setGenerationResult(null); // Clear previous results
  };

  const resetApp = () => {
    setUploadedImage(null);
    setGenerationResult(null);
    setIsGenerating(false);
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>👗 AI Clothing Showcase</h1>
        <p>Transform your clothing items into professional catalog displays using AI</p>
      </header>

      <main className="app-main">
        <div className="controls-section">
          <ClothingShowcase
            onGenerate={handleGenerate}
            isGenerating={isGenerating}
            uploadedImage={uploadedImage}
            onImageUpload={handleImageUpload}
          />
          
          {(uploadedImage || generationResult) && (
            <button onClick={resetApp} className="reset-button">
              🔄 Start Over
            </button>
          )}
        </div>

        <div className="results-section">
          <ResultDisplay
            result={generationResult}
            onDownload={handleDownload}
            onRegenerate={handleRegenerate}
            isGenerating={isGenerating}
          />
        </div>
      </main>

      <footer className="app-footer">
        <div className="footer-content">
          <p>&copy; 2025 AI Fashion Catalog Generator</p>
          <p>Powered by Stable Diffusion AI Technology</p>
          <div className="footer-features">
            <span>✨ AI Generation</span>
            <span>� Professional Showcase</span>
            <span>🎨 Custom Backgrounds</span>
            <span>📱 Professional Quality</span>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;

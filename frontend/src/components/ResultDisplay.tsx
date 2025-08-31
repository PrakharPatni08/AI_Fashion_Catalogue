import React from 'react';
import { GenerationResult } from '../services/apiService';
import './FashionCatalog.css';

interface ResultDisplayProps {
  result: GenerationResult | null;
  onDownload: () => void;
  onRegenerate: () => void;
  isGenerating: boolean;
}

const ResultDisplay: React.FC<ResultDisplayProps> = ({
  result,
  onDownload,
  onRegenerate,
  isGenerating
}) => {
  if (isGenerating) {
    return (
      <div className="result-display generating">
        <div className="generation-progress">
          <div className="progress-animation">
            <div className="progress-circle"></div>
            <div className="progress-dots">
              <span></span>
              <span></span>
              <span></span>
            </div>
          </div>
          <h3>🤖 Creating Your Fashion Catalog...</h3>
          <p>AI is generating a professional mockup</p>
          <div className="progress-steps">
            <div className="step active">📸 Analyzing Request</div>
            <div className="step active">👤 Positioning Model</div>
            <div className="step active">👔 Adding Clothing</div>
            <div className="step">✨ Final Touches</div>
          </div>
        </div>
      </div>
    );
  }

  if (!result) {
    return (
      <div className="result-display empty">
        <div className="empty-state">
          <div className="empty-icon">🎨</div>
          <h3>Ready to Create</h3>
          <p>Configure your options and generate your first AI fashion catalog mockup</p>
          <div className="features-list">
            <div className="feature">
              <span className="feature-icon">�</span>
              <span>Clothing Showcase</span>
            </div>
            <div className="feature">
              <span className="feature-icon">🎭</span>
              <span>Professional Backgrounds</span>
            </div>
            <div className="feature">
              <span className="feature-icon">⚡</span>
              <span>Fast Generation</span>
            </div>
            <div className="feature">
              <span className="feature-icon">📱</span>
              <span>Catalog Ready</span>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!result.success) {
    return (
      <div className="result-display error">
        <div className="error-content">
          <div className="error-icon">❌</div>
          <h3>Generation Failed</h3>
          <p>{result.error}</p>
          <button onClick={onRegenerate} className="retry-button">
            🔄 Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="result-display success">
      <div className="result-header">
        <h2>✅ Your AI Fashion Catalog</h2>
        <div className="result-badges">
          <span className="badge quality">🏆 Professional Quality</span>
          <span className="badge ai">🤖 AI Generated</span>
          <span className="badge mode">{result.generation_mode === 'real_ai_generation' ? '🎨 Real AI' : '⚡ Fast Mode'}</span>
        </div>
      </div>

      <div className="result-image-container">
        <img 
          src={result.image} 
          alt="Generated fashion mockup" 
          className="result-image"
        />
        <div className="image-overlay">
          <div className="overlay-info">
            <h4>📊 Generation Details</h4>
            <div className="detail-grid">
              <div className="detail">
                <span className="label">Item:</span>
                <span className="value">{result.clothing}</span>
              </div>
              <div className="detail">
                <span className="label">Background:</span>
                <span className="value">{result.background?.replace('_', ' ')}</span>
              </div>
              <div className="detail">
                <span className="label">Time:</span>
                <span className="value">{result.generation_time}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="result-actions">
        <button onClick={onDownload} className="action-button primary">
          💾 Download Mockup
        </button>
        <button onClick={onRegenerate} className="action-button secondary">
          🔄 Generate New Version
        </button>
      </div>

      {result.prompt_used && (
        <div className="generation-info">
          <h4>🎯 AI Prompt Used:</h4>
          <p className="prompt-text">{result.prompt_used}</p>
        </div>
      )}

      <div className="result-stats">
        <div className="stat">
          <span className="stat-icon">⚡</span>
          <span className="stat-label">Generation Speed</span>
          <span className="stat-value">{result.generation_time}</span>
        </div>
        <div className="stat">
          <span className="stat-icon">🎨</span>
          <span className="stat-label">Quality Mode</span>
          <span className="stat-value">{result.generation_mode === 'real_ai_generation' ? 'Photorealistic' : 'Catalog Style'}</span>
        </div>
        <div className="stat">
          <span className="stat-icon">📐</span>
          <span className="stat-label">Format</span>
          <span className="stat-value">512×768px</span>
        </div>
      </div>
    </div>
  );
};

export default ResultDisplay;
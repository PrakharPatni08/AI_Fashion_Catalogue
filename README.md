# 🤖 AI Fashion Catalog Generator

A complete GenAI project that transforms clothing items into professional fashion catalog mockups using AI technology.

## 🚀 Features

- **AI-Powered Generation**: Uses Stable Diffusion to create realistic fashion mockups
- **Human Model Selection**: Choose from 6 different model types (Male/Female, Casual/Formal/Diverse)
- **Background Themes**: 6 professional backgrounds (Studio, Urban, Natural, Luxury, etc.)
- **Smart Image Processing**: Automatic color extraction and enhancement
- **Professional UI**: React TypeScript frontend with modern design
- **Real-time Generation**: Live AI model processing with progress feedback

## 🏗️ Project Structure

```
fashion-catalog-genai/
├── frontend/                    # React TypeScript frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── ModelSelector.tsx
│   │   │   └── ResultDisplay.tsx
│   │   ├── services/
│   │   │   └── apiService.ts
│   │   ├── App.tsx
│   │   └── index.tsx
│   └── package.json
├── backend/                     # Python Flask API + AI models
│   ├── models/
│   │   ├── fashion_model.py
│   │   └── image_processor.py
│   ├── api/
│   │   └── app.py
│   ├── requirements.txt
│   └── config/
└── README.md
```

## ⚡ Quick Setup & Run

### Prerequisites
- Python 3.10+ (recommended)
- Node.js 16+
- Git
- 8GB+ RAM (for AI models)
- GPU with 6GB+ VRAM (optional, for faster generation)

### 1. Clone and Setup Backend

```bash
cd fashion-catalog-genai/backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\\Scripts\\activate
# macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Start backend server
python api/app.py
```

### 2. Setup Frontend

```bash
# In a new terminal
cd fashion-catalog-genai/frontend

# Install dependencies
npm install

# Start development server
npm start
```

### 3. Access Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000
- **Health Check**: http://localhost:5000/api/health

## 🎯 How to Use

1. **Upload Clothing Item**: Upload an image of the fashion item (optional)
2. **Describe Item**: Write a description of the clothing item
3. **Choose Model**: Select human model type (male/female, casual/formal, diverse)
4. **Select Background**: Pick from 6 professional background themes
5. **Choose Style**: Select photography style (classic, modern, luxury, casual, editorial)
6. **Generate**: Click "Generate Fashion Mockup" and wait for AI processing
7. **Download**: Save your professional catalog image

## 🤖 AI Models Used

- **Stable Diffusion v1.5**: For high-quality image generation
- **Custom Fashion Prompts**: Optimized prompts for fashion catalog generation
- **Color Extraction**: Automatic dominant color detection from uploaded items

## 🛠️ Technical Details

### Backend
- **Flask** + **Flask-CORS** for API
- **PyTorch** + **Diffusers** for AI models
- **PIL** + **OpenCV** for image processing
- **NumPy** for color analysis

### Frontend
- **React 18** + **TypeScript** for type safety
- **Axios** for API communication
- **Modern CSS** with responsive design
- **Progressive loading** and error handling

## 🔧 Configuration

### Environment Variables (Optional)
Create `.env` files for configuration:

**Backend `.env`:**
```
FLASK_ENV=development
MODEL_CACHE_DIR=./models
GENERATION_TIMEOUT=60
```

**Frontend `.env`:**
```
REACT_APP_API_URL=http://localhost:5000
REACT_APP_GENERATION_TIMEOUT=60000
```

## 📦 Deployment

### Backend Deployment
```bash
# Production setup (Python 3.10)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api.app:app
```

### Frontend Deployment
```bash
npm run build
# Deploy build/ folder to your hosting service
```

## 🎨 Customization

### Adding New Model Types
Edit `backend/api/app.py`:
```python
MODEL_TYPES = {
    "your_model": "Your Model Description",
    # ... existing models
}
```

### Adding New Backgrounds
Update the `backgrounds` dictionary in `fashion_model.py`

### Custom Styles
Modify `STYLE_TEMPLATES` in `app.py`

## 🚨 Troubleshooting

### Common Issues

1. **Backend Won't Start**
   - Check Python version (3.8+)
   - Ensure virtual environment is activated
   - Install dependencies: `pip install -r requirements.txt`

2. **AI Model Loading Fails**
   - Check available disk space (models are ~4GB)
   - Ensure stable internet for model download
   - Check GPU memory if using CUDA

3. **Frontend API Errors**
   - Verify backend is running on port 5000
   - Check CORS configuration
   - Ensure proxy setting in package.json

4. **Generation Timeout**
   - Increase timeout in API service
   - Check GPU/CPU resources
   - Monitor backend logs

### Performance Tips

- **GPU Acceleration**: Install CUDA for faster generation
- **Model Caching**: Models download once and cache locally
- **Memory Management**: Close other applications during generation

## 📄 License

MIT License - Feel free to use and modify for your projects.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make your changes
4. Test thoroughly
5. Submit pull request

## 📞 Support

For issues and questions:
- Check troubleshooting section
- Review backend/frontend logs
- Ensure all dependencies are installed
- Verify API connectivity

---

**Built with ❤️ using React, Flask, and Stable Diffusion AI**

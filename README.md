# 🎨 AI Image Generator

A powerful web application that generates high-quality images from text prompts using cutting-edge AI models like Stable Diffusion and DALL-E.

## ✨ Features

- **Multiple AI Models**: Choose from Stable Diffusion, DALL-E, and fast text-to-image generation
- **Beautiful Web Interface**: Modern, responsive design with intuitive user experience
- **Real-time Generation**: Watch your ideas come to life with live image generation
- **Download Support**: Save generated images directly to your device
- **Example Prompts**: Get inspired with curated example prompts
- **Mobile Responsive**: Works perfectly on desktop and mobile devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- CUDA-compatible GPU (recommended for faster generation)
- OpenAI API key (for DALL-E model)

### Installation

1. **Clone or download this project**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd ai-image-generator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp env_example.txt .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=your_actual_api_key_here
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

## 🎯 Usage

1. **Enter a prompt**: Describe the image you want to generate
2. **Select a model**: Choose from the available AI models
3. **Generate**: Click the "Generate Image" button
4. **Download**: Save your generated image

### Example Prompts

- "A majestic dragon flying over a medieval castle at sunset"
- "A futuristic cityscape with flying cars and neon lights"
- "A magical forest with glowing mushrooms and fairy lights"
- "A steampunk airship floating over Victorian London"
- "A cosmic warrior with armor made of stardust"

## 🤖 Available Models

### 1. Stable Diffusion
- **Best for**: High-quality, detailed images with excellent artistic style
- **Speed**: Medium (30-60 seconds)
- **Quality**: Excellent
- **Requirements**: GPU recommended

### 2. DALL-E
- **Best for**: Creative and artistic interpretations
- **Speed**: Fast (10-20 seconds)
- **Quality**: Very high
- **Requirements**: OpenAI API key

### 3. Fast Generation
- **Best for**: Quick concept generation
- **Speed**: Very fast (5-15 seconds)
- **Quality**: Good
- **Requirements**: Minimal

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required for DALL-E model
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Custom model configurations
STABLE_DIFFUSION_MODEL=runwayml/stable-diffusion-v1-5
TEXT_TO_IMAGE_MODEL=CompVis/stable-diffusion-v1-4
```

### Getting OpenAI API Key

1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Go to API Keys section
4. Create a new API key
5. Copy the key and add it to your `.env` file

## 🛠️ Technical Details

### Architecture

- **Backend**: Flask web server
- **Frontend**: Modern HTML/CSS/JavaScript
- **AI Models**: 
  - Stable Diffusion (via diffusers)
  - DALL-E (via OpenAI API)
  - Text-to-Image pipeline (via transformers)

### Dependencies

- **Flask**: Web framework
- **Diffusers**: Stable Diffusion models
- **Transformers**: Hugging Face models
- **PyTorch**: Deep learning framework
- **Pillow**: Image processing
- **OpenAI**: DALL-E API integration

### Model Loading

Models are loaded lazily (on first use) to improve startup time. The application will show loading indicators during model initialization.

## 🔧 Troubleshooting

### Common Issues

1. **"CUDA out of memory"**
   - Reduce image size in the code
   - Use CPU instead of GPU
   - Close other GPU-intensive applications

2. **"OpenAI API key not configured"**
   - Make sure you have a `.env` file
   - Verify your API key is correct
   - Check your OpenAI account has credits

3. **"Model loading failed"**
   - Check internet connection
   - Ensure sufficient disk space
   - Try restarting the application

### Performance Tips

- **GPU**: Use CUDA-compatible GPU for faster generation
- **Memory**: Ensure at least 8GB RAM for optimal performance
- **Storage**: Models are downloaded to cache (~2-4GB)

## 📁 Project Structure

```
ai-image-generator/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── env_example.txt       # Environment variables example
├── templates/
│   └── index.html        # Web interface
└── .env                  # Your environment variables (create this)
```

## 🎨 Customization

### Adding New Models

1. Add model loading function in `app.py`
2. Add generation function
3. Update the frontend to include the new model option
4. Add model to the `/generate` endpoint

### Styling

The web interface uses modern CSS with:
- Gradient backgrounds
- Smooth animations
- Responsive design
- Modern typography

## 🙏 Acknowledgments

- **Stable Diffusion**: CompVis team
- **DALL-E**: OpenAI
- **Hugging Face**: For the transformers library
- **Flask**: Web framework

---

**Happy Image Generating! 🎨✨** 
# 🚀 Quick Start Guide

Get your AI Image Generator running in minutes!

## ⚡ Super Quick Start

1. **Run the setup script:**
   ```bash
   python setup.py
   ```

2. **Start the Flask app:**
   ```bash
   python run_flask.py
   ```

3. **Open your browser to:** `http://localhost:5000`

That's it! 🎉

## 🎯 Alternative Options

### Streamlit Version (More Interactive)
```bash
python run_streamlit.py
```
Then open: `http://localhost:8501`

### Simple Demo (No Heavy Dependencies)
```bash
python demo_simple.py
```

## 🔧 Manual Setup (if needed)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create environment file:**
   ```bash
   cp env_example.txt .env
   ```

3. **Edit .env file** (optional - for DALL-E):
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

4. **Run the app:**
   ```bash
   python app.py
   ```

## 🎨 Usage

1. **Enter a prompt** describing the image you want
2. **Select a model** (Stable Diffusion, DALL-E, or Fast Generation)
3. **Click "Generate Image"**
4. **Download** your generated image

## 💡 Example Prompts

- "A majestic dragon flying over a medieval castle at sunset"
- "A futuristic cityscape with flying cars and neon lights"
- "A magical forest with glowing mushrooms and fairy lights"
- "A steampunk airship floating over Victorian London"
- "A cosmic warrior with armor made of stardust"

## 🆘 Troubleshooting

### "CUDA out of memory"
- Close other GPU applications
- The app will work on CPU (slower)

### "OpenAI API key not configured"
- Only needed for DALL-E model
- Other models work without API keys

### "Model loading failed"
- Check internet connection
- Ensure sufficient disk space (~2-4GB)

## 📱 System Requirements

- **Python 3.8+**
- **8GB+ RAM** (recommended)
- **GPU with CUDA** (optional, for faster generation)
- **2-4GB disk space** (for models)

## 🎯 What's Included

- ✅ **Flask Web App** - Beautiful web interface
- ✅ **Streamlit App** - Interactive dashboard
- ✅ **Simple Demo** - Command-line version
- ✅ **Multiple AI Models** - Stable Diffusion, DALL-E, Fast Generation
- ✅ **Download Support** - Save generated images
- ✅ **Example Prompts** - Get inspired quickly

---

**Happy Image Generating! 🎨✨** 
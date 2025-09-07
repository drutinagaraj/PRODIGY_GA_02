import os
import io
import base64
import requests
from flask import Flask, render_template, request, jsonify, send_file
from PIL import Image
import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
from transformers import pipeline
import openai
from dotenv import load_dotenv
import uuid
import time

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure OpenAI API
openai.api_key = os.getenv('OPENAI_API_KEY')

# Global variables for model loading
stable_diffusion_model = None
text_to_image_pipeline = None

def load_stable_diffusion():
    """Load Stable Diffusion model"""
    global stable_diffusion_model
    if stable_diffusion_model is None:
        print("Loading Stable Diffusion model...")
        model_id = "runwayml/stable-diffusion-v1-5"
        stable_diffusion_model = StableDiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.float16,
            safety_checker=None
        )
        stable_diffusion_model.scheduler = DPMSolverMultistepScheduler.from_config(
            stable_diffusion_model.scheduler.config
        )
        if torch.cuda.is_available():
            stable_diffusion_model = stable_diffusion_model.to("cuda")
        print("Stable Diffusion model loaded successfully!")
    return stable_diffusion_model

def load_text_to_image():
    """Load text-to-image pipeline"""
    global text_to_image_pipeline
    if text_to_image_pipeline is None:
        print("Loading text-to-image pipeline...")
        text_to_image_pipeline = pipeline("text-to-image", model="CompVis/stable-diffusion-v1-4")
        print("Text-to-image pipeline loaded successfully!")
    return text_to_image_pipeline

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_image():
    """Generate image from text prompt"""
    try:
        data = request.get_json()
        prompt = data.get('prompt', '')
        model_type = data.get('model', 'stable_diffusion')
        
        if not prompt:
            return jsonify({'error': 'No prompt provided'}), 400
        
        # Generate image based on model type
        if model_type == 'stable_diffusion':
            image = generate_stable_diffusion(prompt)
        elif model_type == 'dalle':
            image = generate_dalle(prompt)
        elif model_type == 'text_to_image':
            image = generate_text_to_image(prompt)
        else:
            return jsonify({'error': 'Invalid model type'}), 400
        
        # Convert image to base64
        img_buffer = io.BytesIO()
        image.save(img_buffer, format='PNG')
        img_str = base64.b64encode(img_buffer.getvalue()).decode()
        
        return jsonify({
            'success': True,
            'image': img_str,
            'prompt': prompt,
            'model': model_type
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def generate_stable_diffusion(prompt):
    """Generate image using Stable Diffusion"""
    try:
        model = load_stable_diffusion()
        
        # Generate image
        image = model(
            prompt=prompt,
            num_inference_steps=50,
            guidance_scale=7.5,
            height=512,
            width=512
        ).images[0]
        
        return image
    except Exception as e:
        print(f"Error in Stable Diffusion generation: {e}")
        # Return a placeholder image if generation fails
        return create_placeholder_image("Stable Diffusion generation failed")

def generate_dalle(prompt):
    """Generate image using DALL-E (OpenAI API)"""
    try:
        if not openai.api_key:
            raise Exception("OpenAI API key not configured")
        
        response = openai.Image.create(
            prompt=prompt,
            n=1,
            size="512x512"
        )
        
        # Download the image
        image_url = response['data'][0]['url']
        response = requests.get(image_url)
        image = Image.open(io.BytesIO(response.content))
        
        return image
    except Exception as e:
        print(f"Error in DALL-E generation: {e}")
        return create_placeholder_image("DALL-E generation failed")

def generate_text_to_image(prompt):
    """Generate image using text-to-image pipeline"""
    try:
        pipeline = load_text_to_image()
        
        # Generate image
        image = pipeline(prompt)[0]
        
        return image
    except Exception as e:
        print(f"Error in text-to-image generation: {e}")
        return create_placeholder_image("Text-to-image generation failed")

def create_placeholder_image(message):
    """Create a placeholder image with error message"""
    img = Image.new('RGB', (512, 512), color='lightgray')
    return img

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'models_loaded': {
        'stable_diffusion': stable_diffusion_model is not None,
        'text_to_image': text_to_image_pipeline is not None
    }})

if __name__ == '__main__':
    # Pre-load models in background
    print("Starting image generation server...")
    print("Pre-loading models...")
    
    # Load models in background
    try:
        load_stable_diffusion()
    except Exception as e:
        print(f"Warning: Could not load Stable Diffusion model: {e}")
    
    try:
        load_text_to_image()
    except Exception as e:
        print(f"Warning: Could not load text-to-image pipeline: {e}")
    
    print("Server ready!")
    app.run(debug=True, host='0.0.0.0', port=5000) 
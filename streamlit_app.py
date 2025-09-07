import streamlit as st
import os
import io
import base64
import requests
from PIL import Image
import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
from transformers import pipeline
import openai
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

# Configure OpenAI API
openai.api_key = os.getenv('OPENAI_API_KEY')

# Page configuration
st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 1rem;
        background: linear-gradient(90deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .sub-header {
        text-align: center;
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .model-card {
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #e1e5e9;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    .model-card:hover {
        border-color: #667eea;
        transform: translateY(-2px);
    }
    .model-card.selected {
        border-color: #667eea;
        background: #f8f9ff;
    }
    .example-prompt {
        padding: 0.5rem;
        border-radius: 5px;
        background: #f8f9ff;
        margin: 0.25rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    .example-prompt:hover {
        background: #e9ecef;
    }
</style>
""", unsafe_allow_html=True)

# Global variables for model loading
@st.cache_resource
def load_stable_diffusion():
    """Load Stable Diffusion model"""
    try:
        st.info("Loading Stable Diffusion model... This may take a few minutes on first run.")
        model_id = "runwayml/stable-diffusion-v1-5"
        model = StableDiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.float16,
            safety_checker=None
        )
        model.scheduler = DPMSolverMultistepScheduler.from_config(
            model.scheduler.config
        )
        if torch.cuda.is_available():
            model = model.to("cuda")
        st.success("Stable Diffusion model loaded successfully!")
        return model
    except Exception as e:
        st.error(f"Failed to load Stable Diffusion model: {e}")
        return None

@st.cache_resource
def load_text_to_image():
    """Load text-to-image pipeline"""
    try:
        st.info("Loading text-to-image pipeline...")
        pipeline_model = pipeline("text-to-image", model="CompVis/stable-diffusion-v1-4")
        st.success("Text-to-image pipeline loaded successfully!")
        return pipeline_model
    except Exception as e:
        st.error(f"Failed to load text-to-image pipeline: {e}")
        return None

def generate_stable_diffusion(prompt, model):
    """Generate image using Stable Diffusion"""
    try:
        if model is None:
            st.error("Stable Diffusion model not loaded")
            return None
        
        with st.spinner("Generating image with Stable Diffusion..."):
            image = model(
                prompt=prompt,
                num_inference_steps=50,
                guidance_scale=7.5,
                height=512,
                width=512
            ).images[0]
        
        return image
    except Exception as e:
        st.error(f"Error in Stable Diffusion generation: {e}")
        return None

def generate_dalle(prompt):
    """Generate image using DALL-E (OpenAI API)"""
    try:
        if not openai.api_key:
            st.error("OpenAI API key not configured")
            return None
        
        with st.spinner("Generating image with DALL-E..."):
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
        st.error(f"Error in DALL-E generation: {e}")
        return None

def generate_text_to_image(prompt, pipeline_model):
    """Generate image using text-to-image pipeline"""
    try:
        if pipeline_model is None:
            st.error("Text-to-image pipeline not loaded")
            return None
        
        with st.spinner("Generating image with text-to-image pipeline..."):
            image = pipeline_model(prompt)[0]
        
        return image
    except Exception as e:
        st.error(f"Error in text-to-image generation: {e}")
        return None

def main():
    # Header
    st.markdown('<h1 class="main-header">🎨 AI Image Generator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Transform your ideas into stunning visuals with cutting-edge AI models</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Model selection
        st.subheader("Choose Model")
        model_type = st.selectbox(
            "Select AI Model",
            ["Stable Diffusion", "DALL-E", "Fast Generation"],
            help="Choose the AI model for image generation"
        )
        
        # Model descriptions
        model_descriptions = {
            "Stable Diffusion": "High-quality, detailed images with excellent artistic style",
            "DALL-E": "OpenAI's advanced image generation (requires API key)",
            "Fast Generation": "Quick image generation with good quality"
        }
        
        st.info(f"**{model_type}**: {model_descriptions[model_type]}")
        
        # Example prompts
        st.subheader("💡 Example Prompts")
        example_prompts = [
            "A serene Japanese garden with cherry blossoms in spring",
            "A futuristic cityscape with flying cars and neon lights",
            "A magical forest with glowing mushrooms and fairy lights",
            "A steampunk airship floating over Victorian London",
            "A cosmic warrior with armor made of stardust",
            "An underwater palace with coral and sea creatures"
        ]
        
        for prompt in example_prompts:
            if st.button(prompt, key=prompt, help="Click to use this prompt"):
                st.session_state.prompt = prompt
                st.rerun()
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Enter Your Prompt")
        prompt = st.text_area(
            "Describe the image you want to generate",
            value=st.session_state.get('prompt', ''),
            placeholder="e.g., A majestic dragon flying over a medieval castle at sunset",
            height=100
        )
        
        # Generate button
        if st.button("🚀 Generate Image", type="primary", use_container_width=True):
            if not prompt.strip():
                st.error("Please enter a prompt to generate an image.")
            else:
                # Load models based on selection
                if model_type == "Stable Diffusion":
                    model = load_stable_diffusion()
                    image = generate_stable_diffusion(prompt, model)
                elif model_type == "DALL-E":
                    image = generate_dalle(prompt)
                elif model_type == "Fast Generation":
                    pipeline_model = load_text_to_image()
                    image = generate_text_to_image(prompt, pipeline_model)
                
                if image:
                    st.session_state.generated_image = image
                    st.session_state.generated_prompt = prompt
                    st.session_state.generated_model = model_type
                    st.rerun()
    
    with col2:
        st.subheader("📊 Model Status")
        
        # Check model availability
        stable_diffusion_loaded = "stable_diffusion" in st.session_state
        text_to_image_loaded = "text_to_image" in st.session_state
        
        status_col1, status_col2 = st.columns(2)
        
        with status_col1:
            if model_type == "Stable Diffusion":
                if stable_diffusion_loaded:
                    st.success("✅ Loaded")
                else:
                    st.info("⏳ Will load on first use")
            
            if model_type == "Fast Generation":
                if text_to_image_loaded:
                    st.success("✅ Loaded")
                else:
                    st.info("⏳ Will load on first use")
        
        with status_col2:
            if model_type == "DALL-E":
                if openai.api_key:
                    st.success("✅ API Key Configured")
                else:
                    st.error("❌ API Key Missing")
        
        # System info
        st.subheader("💻 System Info")
        st.write(f"**CUDA Available**: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            st.write(f"**GPU**: {torch.cuda.get_device_name()}")
            st.write(f"**Memory**: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
    
    # Display generated image
    if 'generated_image' in st.session_state:
        st.markdown("---")
        st.subheader("🎨 Generated Image")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.image(st.session_state.generated_image, caption="Generated Image", use_column_width=True)
        
        with col2:
            st.write("**Prompt:**", st.session_state.generated_prompt)
            st.write("**Model:**", st.session_state.generated_model)
            
            # Download button
            img_buffer = io.BytesIO()
            st.session_state.generated_image.save(img_buffer, format='PNG')
            img_str = base64.b64encode(img_buffer.getvalue()).decode()
            
            st.download_button(
                label="📥 Download Image",
                data=img_buffer.getvalue(),
                file_name=f"generated_image_{int(time.time())}.png",
                mime="image/png",
                use_container_width=True
            )
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #666;'>Powered by cutting-edge AI models • Created with ❤️</p>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main() 
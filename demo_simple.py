#!/usr/bin/env python3
"""
Simple demo script for image generation using basic libraries
This version doesn't require heavy AI models and can run quickly
"""

import os
import sys
import random
from PIL import Image, ImageDraw, ImageFont
import requests
from io import BytesIO

def create_placeholder_image(prompt, size=(512, 512)):
    """Create a placeholder image with the prompt text"""
    # Create a gradient background
    img = Image.new('RGB', size, color='white')
    draw = ImageDraw.Draw(img)
    
    # Create a simple gradient
    for y in range(size[1]):
        r = int(100 + (y / size[1]) * 155)
        g = int(150 + (y / size[1]) * 105)
        b = int(200 + (y / size[1]) * 55)
        draw.line([(0, y), (size[0], y)], fill=(r, g, b))
    
    # Add some decorative elements
    for _ in range(20):
        x = random.randint(0, size[0])
        y = random.randint(0, size[1])
        radius = random.randint(5, 20)
        color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=color)
    
    # Add text
    try:
        # Try to use a default font
        font = ImageFont.load_default()
    except:
        font = None
    
    # Split prompt into lines
    words = prompt.split()
    lines = []
    current_line = ""
    
    for word in words:
        if len(current_line + " " + word) <= 30:
            current_line += " " + word if current_line else word
        else:
            lines.append(current_line)
            current_line = word
    
    if current_line:
        lines.append(current_line)
    
    # Draw text
    text_color = (255, 255, 255)
    y_offset = size[1] // 2 - (len(lines) * 20) // 2
    
    for i, line in enumerate(lines):
        # Calculate text position
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (size[0] - text_width) // 2
        y = y_offset + i * 25
        
        # Draw text shadow
        draw.text((x+2, y+2), line, fill=(0, 0, 0), font=font)
        # Draw text
        draw.text((x, y), line, fill=text_color, font=font)
    
    return img

def generate_from_unsplash(prompt, size=(512, 512)):
    """Generate image using Unsplash API (free tier)"""
    try:
        # Use Unsplash API to get a relevant image
        access_key = os.getenv('UNSPLASH_ACCESS_KEY')
        if not access_key:
            return None
        
        # Search for images based on prompt
        search_term = prompt.split()[0] if prompt.split() else "nature"
        url = f"https://api.unsplash.com/photos/random?query={search_term}&client_id={access_key}"
        
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            image_url = data['urls']['regular']
            
            # Download the image
            img_response = requests.get(image_url, timeout=10)
            if img_response.status_code == 200:
                img = Image.open(BytesIO(img_response.content))
                img = img.resize(size, Image.Resampling.LANCZOS)
                return img
    except Exception as e:
        print(f"Unsplash API error: {e}")
    
    return None

def main():
    print("🎨 Simple AI Image Generator Demo")
    print("=" * 40)
    
    # Example prompts
    example_prompts = [
        "A serene Japanese garden with cherry blossoms",
        "A futuristic cityscape with flying cars",
        "A magical forest with glowing mushrooms",
        "A steampunk airship floating over London",
        "A cosmic warrior with stardust armor",
        "An underwater palace with coral and sea creatures"
    ]
    
    print("\n💡 Example prompts:")
    for i, prompt in enumerate(example_prompts, 1):
        print(f"   {i}. {prompt}")
    
    print("\n" + "=" * 40)
    
    while True:
        # Get user input
        user_prompt = input("\n📝 Enter your prompt (or 'quit' to exit): ").strip()
        
        if user_prompt.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break
        
        if not user_prompt:
            print("❌ Please enter a prompt")
            continue
        
        print(f"\n🎨 Generating image for: '{user_prompt}'")
        
        # Try to get image from Unsplash first
        image = generate_from_unsplash(user_prompt)
        
        # If Unsplash fails, create placeholder
        if image is None:
            print("📸 Creating placeholder image...")
            image = create_placeholder_image(user_prompt)
        
        # Save the image
        filename = f"generated_{user_prompt.replace(' ', '_')[:20]}_{random.randint(1000, 9999)}.png"
        image.save(filename)
        
        print(f"✅ Image saved as: {filename}")
        
        # Show image info
        print(f"📊 Image size: {image.size}")
        print(f"🎨 Image mode: {image.mode}")
        
        # Ask if user wants to continue
        continue_choice = input("\n🔄 Generate another image? (y/n): ").strip().lower()
        if continue_choice not in ['y', 'yes', '']:
            print("👋 Goodbye!")
            break

if __name__ == "__main__":
    main() 
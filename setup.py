#!/usr/bin/env python3
"""
Setup script for AI Image Generator
Installs dependencies and configures the environment
"""

import os
import sys
import subprocess
import platform

def print_header():
    """Print setup header"""
    print("🎨 AI Image Generator - Setup")
    print("=" * 50)
    print("This script will help you set up the AI Image Generator")
    print("It will install dependencies and configure your environment")
    print()

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} is not supported")
        print("Please install Python 3.8 or higher")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Upgrade pip first
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], 
                      check=True, capture_output=True)
        
        # Install requirements
        if os.path.exists('requirements.txt'):
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                          check=True)
            print("✅ Dependencies installed successfully")
            return True
        else:
            print("❌ requirements.txt not found")
            return False
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def create_env_file():
    """Create .env file from template"""
    print("\n🔧 Setting up environment...")
    
    if os.path.exists('.env'):
        print("✅ .env file already exists")
        return True
    
    if os.path.exists('env_example.txt'):
        try:
            with open('env_example.txt', 'r') as f:
                content = f.read()
            
            with open('.env', 'w') as f:
                f.write(content)
            
            print("✅ Created .env file from template")
            print("📝 Please edit .env to add your OpenAI API key if needed")
            return True
        except Exception as e:
            print(f"❌ Error creating .env file: {e}")
            return False
    else:
        print("❌ env_example.txt not found")
        return False

def check_gpu():
    """Check GPU availability"""
    print("\n🖥️  Checking GPU availability...")
    
    try:
        import torch
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name()
            gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1e9
            print(f"✅ CUDA GPU detected: {gpu_name}")
            print(f"💾 GPU Memory: {gpu_memory:.1f} GB")
            return True
        else:
            print("⚠️  No CUDA GPU detected")
            print("   The app will run on CPU (slower)")
            return False
    except ImportError:
        print("⚠️  PyTorch not installed yet")
        return False

def test_installation():
    """Test the installation"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test basic imports
        import flask
        import torch
        import PIL
        print("✅ Basic dependencies imported successfully")
        
        # Test if we can create a simple image
        from PIL import Image
        test_img = Image.new('RGB', (100, 100), color='red')
        test_img.save('test_image.png')
        os.remove('test_image.png')
        print("✅ Image creation test passed")
        
        return True
    except Exception as e:
        print(f"❌ Installation test failed: {e}")
        return False

def show_next_steps():
    """Show next steps to the user"""
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file to add your OpenAI API key (optional)")
    print("2. Choose how to run the application:")
    print()
    print("   🚀 Flask version (recommended):")
    print("      python run_flask.py")
    print()
    print("   📊 Streamlit version:")
    print("      python run_streamlit.py")
    print()
    print("   🎯 Simple demo:")
    print("      python demo_simple.py")
    print()
    print("📖 For more information, see README.md")

def main():
    """Main setup function"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Failed to install dependencies")
        print("Please try installing manually:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Create environment file
    if not create_env_file():
        print("\n❌ Failed to create environment file")
        sys.exit(1)
    
    # Check GPU
    check_gpu()
    
    # Test installation
    if not test_installation():
        print("\n❌ Installation test failed")
        sys.exit(1)
    
    # Show next steps
    show_next_steps()

if __name__ == "__main__":
    main() 
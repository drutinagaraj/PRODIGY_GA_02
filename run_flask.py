#!/usr/bin/env python3
"""
Simple launcher for the Flask version of the AI Image Generator
"""

import os
import sys
import subprocess
import importlib

def _pip_install(args):
    try:
        print(f"🔧 Attempting to fix dependencies: pip {' '.join(args)}")
        subprocess.check_call([sys.executable, "-m", "pip", *args])
        return True
    except Exception as install_error:
        print(f"❌ Auto-fix failed: {install_error}")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_package_to_module = {
        'flask': 'flask',
        'torch': 'torch',
        'diffusers': 'diffusers',
        'transformers': 'transformers',
        'pillow': 'PIL',  # pillow installs as PIL
        'requests': 'requests',
        'python-dotenv': 'dotenv',  # python-dotenv installs as dotenv
        'accelerate': 'accelerate',
        'safetensors': 'safetensors',
        'openai': 'openai',
        'streamlit': 'streamlit',
        'gradio': 'gradio',
    }
    
    missing_packages = []
    
    for package_name, module_name in required_package_to_module.items():
        try:
            importlib.import_module(module_name)
        except ImportError as import_error:
            # Special auto-fix: diffusers with new huggingface_hub removed cached_download
            if package_name == 'diffusers' and 'cached_download' in str(import_error):
                print("⚠️  Detected diffusers/huggingface_hub mismatch (missing cached_download). Applying fix...")
                if _pip_install(["install", "--quiet", "--disable-pip-version-check", "--no-input", "huggingface_hub==0.16.4"]):
                    try:
                        importlib.invalidate_caches()
                        importlib.import_module(module_name)
                        print("✅ Fixed huggingface_hub version and imported diffusers successfully.")
                        continue
                    except Exception as retry_error:
                        print(f"❌ Retry import after auto-fix failed: {retry_error}")
            missing_packages.append((package_name, str(import_error)))
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package_name, error_message in missing_packages:
            print(f"   - {package_name}")
            if error_message:
                print(f"       ↳ Import error: {error_message}")
        print("\n📦 Install them with:")
        print("   python -m pip install -r requirements.txt")
        return False
    
    # Warn about Python versions that commonly break DL stacks
    try:
        major, minor = sys.version_info[:2]
        if (major, minor) >= (3, 12):
            print("⚠️  Warning: Python %d.%d detected. Some ML packages may not support 3.12/3.13. Prefer 3.11 if you encounter issues." % (major, minor))
    except Exception:
        pass
    
    return True

def main():
    print("🎨 AI Image Generator - Flask Version")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  No .env file found. Creating one from template...")
        if os.path.exists('env_example.txt'):
            with open('env_example.txt', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("✅ Created .env file. Please edit it to add your OpenAI API key if needed.")
        else:
            print("❌ env_example.txt not found")
            sys.exit(1)
    
    # Check if templates directory exists
    if not os.path.exists('templates'):
        print("❌ templates directory not found")
        sys.exit(1)
    
    print("🚀 Starting Flask server...")
    print("📱 Open your browser to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Run the Flask app
        subprocess.run([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main() 
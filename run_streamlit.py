#!/usr/bin/env python3
"""
Simple launcher for the Streamlit version of the AI Image Generator
"""

import os
import sys
import subprocess

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'torch', 'diffusers', 'transformers', 
        'pillow', 'requests', 'python-dotenv', 'openai'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install them with:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def main():
    print("🎨 AI Image Generator - Streamlit Version")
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
    
    # Check if streamlit app exists
    if not os.path.exists('streamlit_app.py'):
        print("❌ streamlit_app.py not found")
        sys.exit(1)
    
    print("🚀 Starting Streamlit server...")
    print("📱 Opening browser automatically...")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Run the Streamlit app
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 
            'streamlit_app.py', '--server.port', '8501'
        ])
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main() 
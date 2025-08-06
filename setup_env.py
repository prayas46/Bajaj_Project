#!/usr/bin/env python3
"""
Environment Setup Script for RAG Agent
This script helps users set up their environment variables
"""

import os
import getpass
from pathlib import Path

def create_env_file():
    """Create .env file with user input"""
    print("🔧 RAG Agent Environment Setup")
    print("=" * 40)
    
    # Check if .env already exists
    if Path(".env").exists():
        print("⚠️  .env file already exists!")
        overwrite = input("Do you want to overwrite it? (y/N): ").lower()
        if overwrite != 'y':
            print("Setup cancelled.")
            return
    
    print("\nPlease provide the following information:")
    print("(Press Enter to use default values where applicable)\n")
    
    # Get OpenAI API key
    openai_key = getpass.getpass("Enter your OpenAI API key: ")
    if not openai_key:
        print("❌ OpenAI API key is required!")
        return
    
    # Get API key for authentication
    api_key = getpass.getpass("Enter your API key for authentication (or press Enter to generate): ")
    if not api_key:
        import secrets
        api_key = secrets.token_urlsafe(32)
        print(f"✅ Generated API key: {api_key}")
    
    # Get other settings
    chroma_path = input("ChromaDB path (default: ./data/vector_store): ").strip()
    if not chroma_path:
        chroma_path = "./data/vector_store"
    
    upload_dir = input("Upload directory (default: ./data/documents): ").strip()
    if not upload_dir:
        upload_dir = "./data/documents"
    
    # Create .env content
    env_content = f"""# RAG Agent Environment Configuration
OPENAI_API_KEY={openai_key}
API_KEY={api_key}
CHROMA_DB_PATH={chroma_path}
UPLOAD_DIR={upload_dir}
"""
    
    # Write .env file
    try:
        with open(".env", "w") as f:
            f.write(env_content)
        print("\n✅ .env file created successfully!")
        
        # Create directories
        os.makedirs("data/documents", exist_ok=True)
        os.makedirs("data/vector_store", exist_ok=True)
        print("✅ Data directories created")
        
        print("\n📋 Next steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Start the server: uvicorn app.main:app --reload")
        print("3. Test the API: python test_rag_agent.py")
        print("4. View docs: http://localhost:8000/docs")
        
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")

def validate_setup():
    """Validate the current setup"""
    print("🔍 Validating RAG Agent Setup")
    print("=" * 40)
    
    # Check .env file
    if not Path(".env").exists():
        print("❌ .env file not found")
        return False
    
    # Check required directories
    required_dirs = ["data/documents", "data/vector_store"]
    for dir_path in required_dirs:
        if not Path(dir_path).exists():
            print(f"❌ Directory not found: {dir_path}")
            return False
    
    # Check requirements.txt
    if not Path("requirements.txt").exists():
        print("❌ requirements.txt not found")
        return False
    
    print("✅ Setup validation passed!")
    return True

def main():
    """Main setup function"""
    print("🚀 RAG Agent Setup")
    print("=" * 40)
    
    choice = input("Choose an option:\n1. Create new .env file\n2. Validate current setup\nEnter choice (1/2): ")
    
    if choice == "1":
        create_env_file()
    elif choice == "2":
        validate_setup()
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main() 
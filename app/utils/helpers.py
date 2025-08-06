import os
import uuid
from typing import List, Dict, Any
from pathlib import Path

def ensure_directory_exists(directory_path: str) -> None:
    """Ensure a directory exists, create if it doesn't"""
    Path(directory_path).mkdir(parents=True, exist_ok=True)

def generate_document_id() -> str:
    """Generate a unique document ID"""
    return str(uuid.uuid4())

def validate_file_type(filename: str, allowed_types: List[str] = None) -> bool:
    """Validate if file type is allowed"""
    if allowed_types is None:
        allowed_types = ['pdf', 'docx', 'doc']
    
    file_extension = filename.split('.')[-1].lower()
    return file_extension in allowed_types

def get_file_size_mb(file_path: str) -> float:
    """Get file size in MB"""
    return os.path.getsize(file_path) / (1024 * 1024)

def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe storage"""
    # Remove or replace unsafe characters
    unsafe_chars = ['<', '>', ':', '"', '|', '?', '*', '\\', '/']
    for char in unsafe_chars:
        filename = filename.replace(char, '_')
    return filename 
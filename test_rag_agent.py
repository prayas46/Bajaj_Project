#!/usr/bin/env python3
"""
Test script for the RAG Agent
This script demonstrates how to use the RAG agent API
"""

import requests
import json
import os
from pathlib import Path

# Configuration
BASE_URL = "http://localhost:8000"
API_KEY = "your_secure_api_key_for_authentication"  # Change this to your actual API key
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/api/v1/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"Status: {response.json()['status']}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {e}")

def test_upload_document():
    """Test document upload (requires a sample PDF file)"""
    print("\nTesting document upload...")
    
    # Check if sample document exists
    sample_files = ["sample_policy.pdf", "test_document.pdf"]
    file_to_upload = None
    
    for file_name in sample_files:
        if Path(file_name).exists():
            file_to_upload = file_name
            break
    
    if not file_to_upload:
        print("⚠️  No sample PDF file found. Skipping upload test.")
        print("   Create a sample_policy.pdf file to test document upload.")
        return None
    
    try:
        with open(file_to_upload, 'rb') as f:
            files = {'files': (file_to_upload, f, 'application/pdf')}
            response = requests.post(
                f"{BASE_URL}/api/v1/documents/upload",
                files=files,
                headers=HEADERS
            )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Document upload successful")
            print(f"Document IDs: {result['document_ids']}")
            print(f"Processed chunks: {result['processed_chunks']}")
            return result['document_ids']
        else:
            print(f"❌ Document upload failed: {response.status_code}")
            print(f"Error: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Document upload error: {e}")
        return None

def test_query_processing(document_ids=None):
    """Test query processing"""
    print("\nTesting query processing...")
    
    # Sample queries to test
    test_queries = [
        "46-year-old male, knee surgery in Pune, 3-month-old insurance policy",
        "35-year-old female, heart bypass surgery, 1-year policy",
        "50-year-old male, cataract surgery, 6-month policy"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\nQuery {i}: {query}")
        
        try:
            payload = {
                "query": query,
                "document_ids": document_ids if document_ids else []
            }
            
            response = requests.post(
                f"{BASE_URL}/api/v1/query/process",
                json=payload,
                headers=HEADERS
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ Query processed successfully")
                print(f"Decision: {result['decision']}")
                print(f"Amount: {result['amount']}")
                print(f"Confidence: {result['confidence_score']}")
                print(f"Processing time: {result['processing_time']}")
                
                # Print justification summary
                if 'justification' in result:
                    print(f"Summary: {result['justification']['summary']}")
                    
            else:
                print(f"❌ Query processing failed: {response.status_code}")
                print(f"Error: {response.text}")
                
        except Exception as e:
            print(f"❌ Query processing error: {e}")

def create_sample_policy():
    """Create a sample policy document for testing"""
    print("\nCreating sample policy document...")
    
    sample_content = """
    INSURANCE POLICY DOCUMENT
    
    Coverage Details:
    - Orthopedic surgeries including knee replacement are covered
    - Waiting period: 90 days for surgical procedures
    - Maximum coverage: 5,00,000 INR
    - Age limit: 18-65 years
    
    Exclusions:
    - Pre-existing conditions
    - Cosmetic surgeries
    - Experimental treatments
    
    Claim Process:
    1. Submit claim within 30 days of procedure
    2. Provide medical certificates
    3. Include hospital bills and receipts
    
    Coverage Limits:
    - Room rent: 5000 INR per day
    - ICU charges: 10000 INR per day
    - Medicine expenses: 20% of total claim
    """
    
    try:
        with open("sample_policy.txt", "w") as f:
            f.write(sample_content)
        print("✅ Sample policy document created: sample_policy.txt")
        print("   Note: This is a text file. For full testing, convert to PDF.")
    except Exception as e:
        print(f"❌ Error creating sample document: {e}")

def main():
    """Main test function"""
    print("🚀 RAG Agent Test Suite")
    print("=" * 50)
    
    # Test health check
    test_health_check()
    
    # Create sample document if it doesn't exist
    if not Path("sample_policy.txt").exists():
        create_sample_policy()
    
    # Test document upload
    document_ids = test_upload_document()
    
    # Test query processing
    test_query_processing(document_ids)
    
    print("\n" + "=" * 50)
    print("🎉 Test suite completed!")
    print("\nNext steps:")
    print("1. Upload your actual policy documents")
    print("2. Test with real queries")
    print("3. Check the API documentation at http://localhost:8000/docs")

if __name__ == "__main__":
    main() 
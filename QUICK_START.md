# 🚀 Quick Start Guide - RAG Agent

## Get Started in 5 Minutes

### 1. Setup Environment
```bash
# Run the environment setup script
python setup_env.py

# Or manually create .env file:
OPENAI_API_KEY=your_openai_api_key_here
API_KEY=your_secure_api_key_for_authentication
CHROMA_DB_PATH=./data/vector_store
UPLOAD_DIR=./data/documents
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the Server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Test the API
```bash
# Test health check
curl http://localhost:8000/api/v1/health

# Run the test script
python test_rag_agent.py
```

### 5. Access Documentation
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/v1/health

## Example Usage

### Upload a Document
```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -H "Authorization: Bearer your-api-key" \
  -F "files=@your_policy.pdf"
```

### Process a Query
```bash
curl -X POST "http://localhost:8000/api/v1/query/process" \
  -H "Authorization: Bearer your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "46-year-old male, knee surgery in Pune, 3-month-old insurance policy"
  }'
```

## Sample Response
```json
{
  "decision": "approved",
  "amount": 50000.0,
  "currency": "INR",
  "confidence_score": 0.85,
  "justification": {
    "summary": "Knee surgery is covered under the policy with 90-day waiting period satisfied",
    "supporting_clauses": [...],
    "decision_factors": [...]
  },
  "processing_time": "2.34s",
  "query_id": "uuid-query-123"
}
```

## Docker Deployment
```bash
# Build and run with Docker
docker-compose up --build

# Or build manually
docker build -t rag-agent .
docker run -p 8000:8000 rag-agent
```

## Troubleshooting

### Common Issues:
1. **OpenAI API Key Error**: Make sure your API key is valid and has credits
2. **Port Already in Use**: Change port with `--port 8001`
3. **Permission Errors**: Check file permissions for data directories
4. **Memory Issues**: Reduce chunk size in `document_processor.py`

### Need Help?
- Check the full README.md for detailed documentation
- Run `python test_rag_agent.py` for testing
- View API docs at http://localhost:8000/docs

## Next Steps
1. Upload your actual policy documents
2. Customize the prompts in `query_processor.py`
3. Adjust chunk sizes for your documents
4. Deploy to production with Docker or cloud platforms 
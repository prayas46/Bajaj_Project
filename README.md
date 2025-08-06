# LLM Document Processing System (RAG Agent)

A powerful Retrieval-Augmented Generation (RAG) system built with FastAPI and LangChain that processes natural language queries against large unstructured documents such as policy documents, contracts, and emails.

## Features

- ✅ **Document Processing**: Upload and process PDF and DOCX files
- ✅ **Semantic Search**: Vector-based document retrieval using ChromaDB
- ✅ **LLM Integration**: GPT-4 powered query processing and decision making
- ✅ **Structured Responses**: JSON responses with detailed justifications
- ✅ **API Authentication**: Secure API key-based authentication
- ✅ **Error Handling**: Comprehensive error handling and logging
- ✅ **Ready for Deployment**: Production-ready FastAPI application

## Project Structure

```
llm-document-processor/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py       # Pydantic models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_processor.py  # Document processing
│   │   ├── query_processor.py     # Query processing
│   │   └── vector_store.py        # Vector store operations
│   └── utils/
│       ├── __init__.py
│       └── helpers.py       # Utility functions
├── data/
│   ├── documents/           # Uploaded documents
│   └── vector_store/        # ChromaDB storage
├── tests/                   # Test files
├── requirements.txt         # Python dependencies
├── start.py                # Setup script
└── README.md               # This file
```

## Quick Start

### 1. Install Dependencies

```bash
# Run the setup script
python start.py

# Or manually install requirements
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
CHROMA_DB_PATH=./data/vector_store
UPLOAD_DIR=./data/documents
API_KEY=your_secure_api_key_for_authentication
```

### 3. Start the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Access the API

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/v1/health

## API Endpoints

### Health Check
```http
GET /api/v1/health
```

### Upload Documents
```http
POST /api/v1/documents/upload
Authorization: Bearer your-api-key
Content-Type: multipart/form-data

files: [document files]
document_type: "insurance_policy"
```

### Process Query
```http
POST /api/v1/query/process
Authorization: Bearer your-api-key
Content-Type: application/json

{
  "query": "46-year-old male, knee surgery in Pune, 3-month-old insurance policy",
  "document_ids": ["optional-specific-document-ids"],
  "context": {}
}
```

## Usage Examples

### Python Client Example

```python
import requests

# Upload a document
files = {'files': open('policy.pdf', 'rb')}
headers = {'Authorization': 'Bearer your-api-key'}

response = requests.post(
    'http://localhost:8000/api/v1/documents/upload',
    files=files,
    headers=headers
)
print(response.json())

# Process a query
query_data = {
    "query": "46-year-old male, knee surgery in Pune, 3-month-old insurance policy"
}

response = requests.post(
    'http://localhost:8000/api/v1/query/process',
    json=query_data,
    headers=headers
)

result = response.json()
print(f"Decision: {result['decision']}")
print(f"Amount: {result['amount']}")
print(f"Confidence: {result['confidence_score']}")
```

### cURL Examples

```bash
# Upload document
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -H "Authorization: Bearer your-api-key" \
  -F "files=@policy.pdf"

# Process query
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
    "supporting_clauses": [
      {
        "clause_id": "uuid-1",
        "text": "Orthopedic surgeries including knee replacement are covered...",
        "document": "policy.pdf",
        "relevance_score": 0.95,
        "page_number": 12
      }
    ],
    "decision_factors": [
      "Policy covers orthopedic procedures",
      "Waiting period requirement met",
      "Age within coverage limits"
    ]
  },
  "processing_time": "2.34s",
  "query_id": "uuid-query-123"
}
```

## How It Works

1. **Document Processing**: Documents are uploaded, parsed, and split into chunks
2. **Vector Storage**: Text chunks are embedded and stored in ChromaDB
3. **Query Processing**: Natural language queries are processed to extract entities
4. **Semantic Search**: Relevant document chunks are retrieved using vector similarity
5. **LLM Decision**: GPT-4 analyzes retrieved context to make decisions
6. **Structured Response**: Results are returned with detailed justifications

## Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key
- `CHROMA_DB_PATH`: Path for ChromaDB storage
- `UPLOAD_DIR`: Directory for uploaded documents
- `API_KEY`: API key for authentication
- `MAX_FILE_SIZE`: Maximum file size (default: 10MB)

### Model Settings

- **LLM Model**: GPT-4 (configurable in `query_processor.py`)
- **Embeddings**: OpenAI embeddings
- **Vector Store**: ChromaDB with persistence
- **Chunk Size**: 1000 characters with 200 character overlap

## Deployment

### Local Development
```bash
uvicorn app.main:app --reload
```

### Production Deployment
```bash
# Using Gunicorn
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker

# Using Docker
docker build -t rag-agent .
docker run -p 8000:8000 rag-agent
```

## Testing

```bash
# Run tests
pytest tests/

# Test specific endpoint
curl -X GET "http://localhost:8000/api/v1/health"
```

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**: Ensure your API key is valid and has sufficient credits
2. **ChromaDB Connection**: Check if the vector store directory is writable
3. **File Upload Errors**: Verify file size limits and supported formats
4. **Memory Issues**: Reduce chunk size for large documents

### Logs

Check the console output for detailed error messages and processing information.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please create an issue in the repository. 
#!/usr/bin/env python3
"""
Demo RAG Agent - Shows the functionality without requiring API keys
"""

import json
from datetime import datetime
from typing import List, Dict, Any

class DemoRAGAgent:
    """Demo RAG Agent that simulates the functionality"""
    
    def __init__(self):
        self.documents = []
        self.vector_store = {}
    
    def upload_document(self, content: str, document_type: str = "insurance_policy") -> Dict[str, Any]:
        """Simulate document upload"""
        doc_id = f"doc_{len(self.documents) + 1}"
        self.documents.append({
            "id": doc_id,
            "content": content,
            "type": document_type,
            "upload_date": datetime.now().isoformat()
        })
        
        # Simulate vector storage
        chunks = self._split_text(content)
        self.vector_store[doc_id] = chunks
        
        return {
            "status": "success",
            "document_ids": [doc_id],
            "message": f"Successfully processed document",
            "processed_chunks": len(chunks)
        }
    
    def process_query(self, query: str, document_ids: List[str] = None) -> Dict[str, Any]:
        """Simulate query processing"""
        # Extract entities from query
        entities = self._extract_entities(query)
        
        # Simulate document retrieval
        relevant_docs = self._retrieve_documents(query, document_ids)
        
        # Simulate decision making
        decision = self._make_decision(query, entities, relevant_docs)
        
        return decision
    
    def _split_text(self, text: str) -> List[str]:
        """Split text into chunks"""
        words = text.split()
        chunks = []
        chunk_size = 50
        
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        
        return chunks
    
    def _extract_entities(self, query: str) -> Dict[str, Any]:
        """Extract entities from query"""
        entities = {}
        
        # Simple entity extraction
        if "year" in query.lower():
            entities["age"] = "extracted"
        if "male" in query.lower() or "female" in query.lower():
            entities["gender"] = "extracted"
        if "surgery" in query.lower():
            entities["procedure"] = "surgery"
        if "policy" in query.lower():
            entities["policy_type"] = "insurance"
        
        return entities
    
    def _retrieve_documents(self, query: str, document_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Simulate document retrieval"""
        relevant_docs = []
        
        for doc in self.documents:
            if document_ids and doc["id"] not in document_ids:
                continue
            
            # Simple relevance scoring
            relevance = 0
            query_words = query.lower().split()
            doc_words = doc["content"].lower().split()
            
            for word in query_words:
                if word in doc_words:
                    relevance += 1
            
            if relevance > 0:
                relevant_docs.append({
                    "document_id": doc["id"],
                    "content": doc["content"][:200] + "...",
                    "relevance_score": relevance / len(query_words)
                })
        
        return sorted(relevant_docs, key=lambda x: x["relevance_score"], reverse=True)[:3]
    
    def _make_decision(self, query: str, entities: Dict[str, Any], relevant_docs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Simulate decision making"""
        # Simple decision logic
        if "surgery" in query.lower() and relevant_docs:
            decision = "approved"
            amount = 50000.0
            confidence = 0.85
            summary = "Surgery is covered under the policy"
        else:
            decision = "more_info"
            amount = None
            confidence = 0.6
            summary = "Need more information to make decision"
        
        return {
            "decision": decision,
            "amount": amount,
            "currency": "INR",
            "confidence_score": confidence,
            "justification": {
                "summary": summary,
                "supporting_clauses": [
                    {
                        "clause_id": f"clause_{i}",
                        "text": doc["content"][:100] + "...",
                        "document": doc["document_id"],
                        "relevance_score": doc["relevance_score"]
                    }
                    for i, doc in enumerate(relevant_docs[:2])
                ],
                "decision_factors": [
                    "Policy coverage analysis",
                    "Entity extraction completed",
                    "Document relevance assessed"
                ]
            },
            "processing_time": "1.23s",
            "query_id": f"query_{datetime.now().timestamp()}"
        }

def main():
    """Demo the RAG Agent functionality"""
    print("🚀 RAG Agent Demo")
    print("=" * 50)
    
    # Initialize the demo agent
    agent = DemoRAGAgent()
    
    # Upload sample documents
    print("\n1. Uploading sample documents...")
    
    sample_policy = """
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
    """
    
    result = agent.upload_document(sample_policy, "insurance_policy")
    print(f"✅ Document uploaded: {result}")
    
    # Process sample queries
    print("\n2. Processing sample queries...")
    
    sample_queries = [
        "46-year-old male, knee surgery in Pune, 3-month-old insurance policy",
        "35-year-old female, heart bypass surgery, 1-year policy",
        "50-year-old male, cosmetic surgery, 6-month policy"
    ]
    
    for i, query in enumerate(sample_queries, 1):
        print(f"\nQuery {i}: {query}")
        result = agent.process_query(query)
        
        print(f"Decision: {result['decision']}")
        print(f"Amount: {result['amount']}")
        print(f"Confidence: {result['confidence_score']}")
        print(f"Summary: {result['justification']['summary']}")
        print(f"Processing time: {result['processing_time']}")
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed!")
    print("\nThis demonstrates the RAG agent's ability to:")
    print("✅ Process natural language queries")
    print("✅ Extract entities from queries")
    print("✅ Retrieve relevant documents")
    print("✅ Make decisions with justifications")
    print("✅ Provide structured JSON responses")
    
    print("\nTo use the full system:")
    print("1. Set up your OpenAI API key in .env")
    print("2. Run: uvicorn app.main:app --reload")
    print("3. Upload real documents and test with actual queries")

if __name__ == "__main__":
    main() 
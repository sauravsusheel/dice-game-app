"""
Ollama LLM Service
Handles communication with local Ollama instance for SQL generation and insights
"""

import requests
import json
from typing import Optional, Dict, Any
import os

# Ollama configuration
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama2")
OLLAMA_TIMEOUT = 120  # seconds

def check_ollama_connection() -> bool:
    """
    Check if Ollama is running and accessible
    
    Returns:
        True if Ollama is accessible, False otherwise
    """
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Ollama connection failed: {e}")
        return False

def get_available_models() -> list:
    """
    Get list of available models in Ollama
    
    Returns:
        List of available model names
    """
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            data = response.json()
            models = [model['name'] for model in data.get('models', [])]
            return models
        return []
    except Exception as e:
        print(f"Error fetching models: {e}")
        return []

def generate_sql_query(user_query: str, schema_info: str) -> Optional[str]:
    """
    Generate SQL query from natural language using Ollama
    
    Args:
        user_query: Natural language query from user
        schema_info: Database schema information
    
    Returns:
        Generated SQL query or None if failed
    """
    try:
        prompt = f"""You are a SQL expert. Convert the following natural language question into a SQL query.

Database Schema:
{schema_info}

Question: {user_query}

Generate ONLY the SQL query without any explanation. The query should be valid SQL that can be executed directly.
Return only the SQL query, nothing else."""

        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.1  # Lower temperature for more deterministic SQL
            },
            timeout=OLLAMA_TIMEOUT
        )

        if response.status_code == 200:
            data = response.json()
            sql_query = data.get('response', '').strip()
            
            # Clean up the response
            if sql_query:
                # Remove markdown code blocks if present
                if sql_query.startswith('```'):
                    sql_query = sql_query.split('```')[1]
                    if sql_query.startswith('sql'):
                        sql_query = sql_query[3:]
                sql_query = sql_query.strip()
                
                print(f"✓ Generated SQL: {sql_query[:100]}...")
                return sql_query
        
        return None
    
    except requests.exceptions.Timeout:
        print("❌ Ollama request timed out")
        return None
    except Exception as e:
        print(f"Error generating SQL: {e}")
        return None

def generate_insights(query_result: str, user_query: str) -> Optional[str]:
    """
    Generate business insights from query results using Ollama
    
    Args:
        query_result: JSON string of query results
        user_query: Original user query
    
    Returns:
        Generated insights or None if failed
    """
    try:
        prompt = f"""You are a business analyst. Analyze the following data and provide insights.

Original Question: {user_query}

Data Results:
{query_result}

Provide insights including:
1. Key trends or patterns
2. Highest and lowest values
3. Business recommendations
4. Notable observations

Keep the response concise and actionable."""

        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.7  # Higher temperature for more creative insights
            },
            timeout=OLLAMA_TIMEOUT
        )

        if response.status_code == 200:
            data = response.json()
            insights = data.get('response', '').strip()
            
            if insights:
                print(f"✓ Generated insights: {insights[:100]}...")
                return insights
        
        return None
    
    except requests.exceptions.Timeout:
        print("❌ Ollama request timed out")
        return None
    except Exception as e:
        print(f"Error generating insights: {e}")
        return None

def test_ollama_connection() -> Dict[str, Any]:
    """
    Test Ollama connection and return status
    
    Returns:
        Dictionary with connection status and available models
    """
    try:
        is_connected = check_ollama_connection()
        models = get_available_models() if is_connected else []
        
        return {
            "connected": is_connected,
            "base_url": OLLAMA_BASE_URL,
            "model": OLLAMA_MODEL,
            "available_models": models,
            "status": "✓ Connected" if is_connected else "❌ Not connected"
        }
    except Exception as e:
        return {
            "connected": False,
            "base_url": OLLAMA_BASE_URL,
            "model": OLLAMA_MODEL,
            "available_models": [],
            "status": f"❌ Error: {str(e)}"
        }

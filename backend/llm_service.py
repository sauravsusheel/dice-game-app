"""
LLM Service - Google Gemini API Integration
Handles SQL generation and insights using Google Gemini API
"""

import google.generativeai as genai
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def initialize_llm() -> Dict[str, Any]:
    """
    Initialize LLM service and configure Gemini API
    
    Returns:
        Status dictionary
    """
    try:
        if not GEMINI_API_KEY:
            print("⚠️  WARNING: GEMINI_API_KEY not found in .env file")
            print("Please create backend/.env with: GEMINI_API_KEY=your_key_here")
            return {
                "connected": False,
                "status": "API key not configured"
            }
        
        genai.configure(api_key=GEMINI_API_KEY)
        print(f"✅ Gemini API configured successfully")
        print(f"   API Key length: {len(GEMINI_API_KEY)}")
        
        return {
            "connected": True,
            "status": "Connected"
        }
    
    except Exception as e:
        print(f"❌ Error configuring Gemini API: {e}")
        return {
            "connected": False,
            "status": f"Error: {str(e)}"
        }

def generate_sql(user_query: str, schema_info: str, table_name: str) -> Dict[str, Any]:
    """
    Generate SQL query from natural language using Gemini API
    
    Args:
        user_query: Natural language query
        schema_info: Database schema information
        table_name: Target table name
    
    Returns:
        Dictionary with success status and SQL query
    """
    try:
        if not GEMINI_API_KEY:
            return {
                "success": False,
                "error": "Gemini API key not configured"
            }
        
        # Create schema context
        schema_context = f"Database schema:\n{schema_info}\n\nFocus on table: {table_name}"
        
        prompt = f"""You are a SQL expert. Convert the following natural language question into a SQL query.

Database Schema:
{schema_context}

Question: {user_query}

Generate ONLY the SQL query without any explanation. The query should be valid SQL that can be executed directly.
Return only the SQL query, nothing else."""

        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)
        
        if response and response.text:
            sql_query = response.text.strip()
            
            # Clean up the response
            if sql_query.startswith('```'):
                sql_query = sql_query.split('```')[1]
                if sql_query.startswith('sql'):
                    sql_query = sql_query[3:]
            sql_query = sql_query.strip()
            
            return {
                "success": True,
                "sql": sql_query
            }
        
        return {
            "success": False,
            "error": "Failed to generate SQL query from Gemini"
        }
    
    except Exception as e:
        error_msg = str(e)
        return {
            "success": False,
            "error": f"SQL generation error: {error_msg}"
        }

def generate_insights(user_query: str, query_result: list) -> Optional[str]:
    """
    Generate business insights from query results using Gemini API
    
    Args:
        user_query: Original user query
        query_result: Query results as list of dictionaries
    
    Returns:
        Generated insights or None
    """
    try:
        if not GEMINI_API_KEY:
            return None
        
        # Convert results to formatted string (limit to first 10 rows)
        result_text = ""
        for i, row in enumerate(query_result[:10]):
            result_text += f"Row {i+1}: {row}\n"
        
        prompt = f"""You are a business analyst. Analyze the following data and provide insights.

Original Question: {user_query}

Data Results:
{result_text}

Provide insights including:
1. Key trends or patterns
2. Highest and lowest values
3. Business recommendations
4. Notable observations

Keep the response concise and actionable."""

        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)
        
        if response and response.text:
            return response.text.strip()
        
        return None
    
    except Exception as e:
        print(f"Error generating insights: {e}")
        return None

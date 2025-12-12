from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
import requests
import json
import os
from dotenv import load_dotenv
from requests.exceptions import RequestException, ConnectionError, Timeout

# Load environment variables from .env file
load_dotenv()

app = FastAPI()


class MessageInput(BaseModel):
    message: str

class SummaryInput(BaseModel):
    summary: str


# Load API key from environment variable
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY environment variable is not set. Please set it in your .env file or environment.")

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions" 


def summarize_message(message: str) -> str:
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant that summarizes messages in one clear sentence."
            },
            {
                "role": "user",
                "content": f"Summarize this message in one clear sentence: {message}"
            }
        ],
        "temperature": 0.7,
        "max_tokens": 150
    }
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=10)
        if response.status_code == 200:
            data = response.json()
           
            if "choices" in data and len(data["choices"]) > 0:
                return data["choices"][0]["message"]["content"].strip()
            else:
                raise Exception(f"Unexpected Groq API response structure: {data}")
        else:
            raise Exception(f"Groq API Error ({response.status_code}): {response.text}")
    except ConnectionError as e:
        raise Exception(f"Failed to connect to Groq API. Please check your internet connection and DNS settings. Error: {str(e)}")
    except Timeout as e:
        raise Exception(f"Request to Groq API timed out. Error: {str(e)}")
    except RequestException as e:
        raise Exception(f"Network error when calling Groq API: {str(e)}")


def generate_recommendation(summary: str) -> str:
    """
    Mini AI Pipeline: Takes a summary and returns a one-sentence recommendation.
    This function can be called separately or integrated into workflows.
    """
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant that provides actionable recommendations in one clear sentence."
            },
            {
                "role": "user",
                "content": f"Based on this summary, provide one clear sentence recommendation: {summary}"
            }
        ],
        "temperature": 0.7,
        "max_tokens": 100
    }
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if "choices" in data and len(data["choices"]) > 0:
                return data["choices"][0]["message"]["content"].strip()
            else:
                
                return f"Consider reviewing the summary: {summary[:50]}..."
        else:
            
            return f"Consider taking action based on: {summary[:50]}..."
    except Exception:
       
        return f"Consider taking action based on: {summary[:50]}..."

@app.post("/nevie/test")
def nevie_test(input_data: MessageInput):
    """
    API endpoint that validates input, calls Groq API to summarize the message,
    and returns the summary with status and timestamp.
    """
    try:
     
        message = input_data.message.strip()
        if not message:
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
      
        summary = summarize_message(message)
        
       
        timestamp = datetime.utcnow().isoformat()
        
       
        log_entry = {
            "timestamp": timestamp,
            "message": message,
            "summary": summary
        }
        print(json.dumps(log_entry))  

       
        return {
            "status": "ok",
            "summary": summary,
            "timestamp": timestamp
        }
    
    except HTTPException:
    
        raise
    except Exception as e:
      
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.post("/nevie/recommendation")
def nevie_recommendation(input_data: SummaryInput):
    """
    Mini AI Pipeline endpoint: Takes a summary and returns a one-sentence recommendation.
    This can be called from n8n workflow after getting the summary from /nevie/test.
    """
    try:
     
        summary = input_data.summary.strip()
        if not summary:
            raise HTTPException(status_code=400, detail="Summary cannot be empty")
        
    
        recommendation = generate_recommendation(summary)
        
    
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "summary": summary,
            "recommendation": recommendation
        }
        print(json.dumps(log_entry))
        
        return {
            "status": "ok",
            "recommendation": recommendation,
            "timestamp": datetime.utcnow().isoformat()
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

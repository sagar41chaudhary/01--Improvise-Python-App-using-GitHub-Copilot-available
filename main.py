"""
FastAPI Application for SHA-256 Checksum Generation

This module provides a simple REST API built with FastAPI that accepts text input
and generates SHA-256 checksums. The application includes two endpoints for checksum
generation and a welcome endpoint.

Endpoints:
    - GET /: Welcome endpoint with developer information
    - POST /checksum: Generate SHA-256 checksum of provided text
    - POST /generate: Alternative endpoint for SHA-256 checksum generation
"""

from fastapi import FastAPI
from pydantic import BaseModel
import hashlib

# Initialize FastAPI application
app = FastAPI()


class TextRequest(BaseModel):
    """
    Pydantic model for text input validation.
    
    This model defines the structure of the JSON request body for endpoints
    that require text input. Pydantic automatically validates incoming JSON
    to ensure it contains a 'text' field of type string.
    
    Attributes:
        text (str): The input text for which to generate a checksum.
    """
    text: str


@app.get("/")
def read_root():
    """
    Welcome endpoint that provides API information.
    
    Returns:
        dict: A welcome message with developer information.
    """
    return {"message": "Welcome to the API! Developed by Sagar Chaudhary"}


@app.post("/checksum")
def get_checksum(request: TextRequest):
    """
    Generate SHA-256 checksum of provided text.
    
    This endpoint accepts a TextRequest containing text and computes its
    SHA-256 checksum. The checksum is a 64-character hexadecimal string
    that uniquely represents the input text.
    
    Args:
        request (TextRequest): JSON body containing the 'text' field
        
    Returns:
        dict: A dictionary with the 'checksum' key containing the SHA-256 hash
        
    Example:
        POST /checksum
        {"text": "hello world"}
        Response: {"checksum": "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"}
    """
    checksum = hashlib.sha256(request.text.encode()).hexdigest()
    return {"checksum": checksum}


@app.post("/generate")
def generate_checksum(request: TextRequest):
    """
    Generate SHA-256 checksum of provided text (alternative endpoint).
    
    This endpoint provides an alternative route to the /checksum endpoint
    for generating SHA-256 checksums. It accepts a TextRequest containing
    text and returns the computed checksum.
    
    Args:
        request (TextRequest): JSON body containing the 'text' field
        
    Returns:
        dict: A dictionary with the 'checksum' key containing the SHA-256 hash
        
    Example:
        POST /generate
        {"text": "test data"}
        Response: {"checksum": "916f0027a575074ce72a331777c3478d6513f786a591bd892da1a577bf2335f"}
    """
    checksum = hashlib.sha256(request.text.encode()).hexdigest()
    return {"checksum": checksum}


# ============================================================================
# Test cases for the /generate endpoint using FastAPI TestClient
# ============================================================================

from fastapi.testclient import TestClient

client = TestClient(app)


def test_generate_valid_text():
    """
    Test /generate endpoint with valid text input.
    
    Verifies that:
    - The endpoint returns a 200 status code
    - The response contains a 'checksum' key
    - The checksum is a valid 64-character hexadecimal string
    - The checksum matches the expected SHA-256 hash
    """
    test_text = "hello world"
    response = client.post("/generate", json={"text": test_text})
    
    assert response.status_code == 200
    
    response_data = response.json()
    assert "checksum" in response_data
    
    checksum = response_data["checksum"]
    assert len(checksum) == 64
    assert all(c in "0123456789abcdef" for c in checksum)
    
    expected_checksum = hashlib.sha256(test_text.encode()).hexdigest()
    assert checksum == expected_checksum


def test_generate_empty_text():
    """
    Test /generate endpoint with empty text input.
    
    Verifies that:
    - The endpoint returns a 200 status code
    - The response contains a 'checksum' key
    - The checksum is the SHA-256 hash of an empty string
    - The checksum matches the expected SHA-256 hash of empty string
    """
    test_text = ""
    response = client.post("/generate", json={"text": test_text})
    
    assert response.status_code == 200
    
    response_data = response.json()
    assert "checksum" in response_data
    
    expected_checksum = hashlib.sha256(test_text.encode()).hexdigest()
    checksum = response_data["checksum"]
    assert checksum == expected_checksum


def test_generate_checksum_correctness():
    """
    Test that /generate endpoint produces correct SHA-256 checksums.
    
    Tests multiple text inputs to ensure the checksum calculation
    is accurate and consistent.
    """
    test_cases = [
        "test",
        "Python",
        "FastAPI",
        "SHA-256 Checksum",
        "123456",
        "!@#$%^&*()",
        "The quick brown fox jumps over the lazy dog"
    ]
    
    for test_text in test_cases:
        response = client.post("/generate", json={"text": test_text})
        
        assert response.status_code == 200
        
        response_data = response.json()
        checksum = response_data["checksum"]
        
        expected_checksum = hashlib.sha256(test_text.encode()).hexdigest()
        
        assert checksum == expected_checksum, \
            f"Checksum mismatch for '{test_text}': got {checksum}, expected {expected_checksum}"



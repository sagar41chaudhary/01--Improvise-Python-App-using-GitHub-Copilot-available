# FastAPI SHA-256 Checksum Generator

A simple and efficient REST API built with FastAPI that generates SHA-256 checksums for text input. This application provides endpoints for computing cryptographic hashes of text strings, useful for data integrity verification and content identification.

**Developed by:** Sagar Chaudhary

## Features

- 🚀 **Fast & Lightweight**: Built with FastAPI for high performance
- 🔐 **SHA-256 Hashing**: Industry-standard cryptographic checksums
- 📝 **Type-Safe**: Pydantic models for automatic validation
- 📚 **Well Documented**: Comprehensive docstrings and API documentation
- ✅ **Fully Tested**: Complete test suite with multiple test cases
- 🎯 **Simple & Clean**: Minimal code, maximum clarity

## API Endpoints

### 1. Welcome Endpoint
**GET** `/`

Returns a welcome message with API information.

**Response:**
```json
{
  "message": "Welcome to the API! Developed by Sagar Chaudhary"
}
```

### 2. Checksum Endpoint
**POST** `/checksum`

Generates a SHA-256 checksum of the provided text.

**Request Body:**
```json
{
  "text": "your text here"
}
```

**Response:**
```json
{
  "checksum": "hash_value_here"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/checksum \
  -H "Content-Type: application/json" \
  -d '{"text": "hello world"}'
```

**Response:**
```json
{
  "checksum": "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"
}
```

### 3. Generate Endpoint
**POST** `/generate`

Alternative endpoint for generating SHA-256 checksums (identical functionality to `/checksum`).

**Request Body:**
```json
{
  "text": "your text here"
}
```

**Response:**
```json
{
  "checksum": "hash_value_here"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "test data"}'
```

## Project Structure

```
.
├── main.py              # FastAPI application with endpoints and tests
├── README.md            # This file
└── .git/                # Git repository
```

## Dependencies

The application requires the following Python packages:

| Package | Version | Purpose |
|---------|---------|---------|
| `fastapi` | Latest | Web framework for building APIs |
| `uvicorn` | Latest | ASGI server for running FastAPI |
| `pydantic` | Latest | Data validation and settings management |
| `pytest` | Latest | Testing framework (development only) |
| `httpx2` | Latest | HTTP client for TestClient (testing) |

### Optional Dependencies

- `pytest`: For running the test suite
- `httpx2`: For running tests with FastAPI TestClient

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Lenin-Kumar-K/01--Improvise-Python-App-using-GitHub-Copilot-available.git
   cd 01--Improvise-Python-App-using-GitHub-Copilot-available
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install required dependencies:**
   ```bash
   pip install fastapi uvicorn pydantic
   ```

4. **(Optional) Install development dependencies for testing:**
   ```bash
   pip install pytest httpx2
   ```

## Running the Application

### Starting the Server

Run the FastAPI application using Uvicorn:

```bash
uvicorn main:app --reload
```

**Options:**
- `--reload`: Automatically restart the server when you make code changes (development mode)
- `--host 0.0.0.0`: Listen on all network interfaces (default: 127.0.0.1)
- `--port 8000`: Port to listen on (default: 8000)

### Full Example

```bash
# Run with custom host and port
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Run in production mode (without reload)
uvicorn main:app --host 0.0.0.0 --port 8000
```

Once running, you can:
- Access the API at `http://localhost:8000`
- View the interactive API documentation at `http://localhost:8000/docs` (Swagger UI)
- Access the alternative API documentation at `http://localhost:8000/redoc` (ReDoc)

## Testing

The application includes comprehensive test cases for the `/generate` endpoint.

### Running Tests

```bash
# Run all tests
pytest main.py -v

# Run a specific test
pytest main.py::test_generate_valid_text -v

# Run tests with coverage
pytest main.py --cov=main
```

### Test Coverage

The test suite includes three main test functions:

1. **test_generate_valid_text()**: Tests the endpoint with valid text input
   - Verifies 200 status code
   - Validates checksum format (64-character hex string)
   - Confirms checksum correctness

2. **test_generate_empty_text()**: Tests with empty string input
   - Verifies 200 status code
   - Validates empty string SHA-256 hash

3. **test_generate_checksum_correctness()**: Tests multiple inputs
   - Verifies accuracy across 7 different test cases
   - Ensures consistent hash generation

## Usage Examples

### Python
```python
import requests

# Generate checksum for text
response = requests.post(
    "http://localhost:8000/generate",
    json={"text": "hello world"}
)

print(response.json())
# Output: {"checksum": "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"}
```

### cURL
```bash
# Get welcome message
curl http://localhost:8000/

# Generate checksum
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "FastAPI"}'

# Using /checksum endpoint
curl -X POST http://localhost:8000/checksum \
  -H "Content-Type: application/json" \
  -d '{"text": "SHA-256"}'
```

### JavaScript/Node.js
```javascript
// Using fetch API
const response = await fetch('http://localhost:8000/generate', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ text: 'hello world' })
});

const data = await response.json();
console.log(data.checksum);
// Output: b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
```

## API Documentation

When running the application, FastAPI automatically generates interactive API documentation:

- **Swagger UI** (OpenAPI): `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

These interfaces allow you to:
- View all available endpoints
- See request/response schemas
- Test endpoints directly in the browser
- Download OpenAPI schema

## Technical Details

### SHA-256 Hashing

The application uses Python's built-in `hashlib` library to compute SHA-256 checksums:

```python
import hashlib

checksum = hashlib.sha256(text.encode()).hexdigest()
```

**Key Points:**
- Input text is encoded to UTF-8 bytes
- SHA-256 produces a 256-bit (32-byte) hash
- Hexadecimal representation results in a 64-character string
- Output is always lowercase hexadecimal

### Request Validation

The `TextRequest` Pydantic model ensures:
- Request must include a `text` field
- Field must be of type `string`
- Automatic validation and error responses for invalid input
- Clear error messages for debugging

## Troubleshooting

### Port Already in Use
```bash
# Use a different port
uvicorn main:app --port 8001
```

### Module Not Found Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
# Or install individually
pip install fastapi uvicorn pydantic
```

### Connection Refused
- Ensure the server is running (`uvicorn main:app`)
- Check the correct host and port
- Verify no firewall is blocking the port

## Project Statistics

- **Lines of Code**: ~190
- **Test Coverage**: 3 comprehensive test cases
- **API Endpoints**: 3 (1 GET, 2 POST)
- **Dependencies**: 3 (fastapi, uvicorn, pydantic)

## License

This project is provided as-is for educational purposes.

## Author

**Sagar Chaudhary** - FastAPI SHA-256 Checksum Generator

## Support

For issues, questions, or suggestions, please refer to the GitHub repository or check the inline documentation in `main.py`.

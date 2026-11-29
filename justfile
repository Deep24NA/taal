set shell := ["powershell.exe", "-NoLogo", "-Command"]

# List available recipes
default:
    @just --list

# Start FastAPI dev server with auto-reload on port 8000
dev:
    Set-Location backend; .\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000

# Start FastAPI server without reload
start:
    Set-Location backend; .\.venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000

# Install backend dependencies
install:
    Set-Location backend; .\.venv\Scripts\python.exe -m pip install -r requirements.txt

# Run backend tests
test:
    Set-Location backend; .\.venv\Scripts\python.exe -m pytest

# Export OpenAPI schema to backend/openapi.json
openapi:
    Set-Location backend; .\.venv\Scripts\python.exe -m scripts.export_openapi

# Fail if backend/openapi.json is out of date
openapi-check:
    Set-Location backend; .\.venv\Scripts\python.exe -m scripts.export_openapi --check

# Save installed packages to backend/requirements.txt
freeze:
    Set-Location backend; .\.venv\Scripts\python.exe -m pip freeze > requirements.txt

# Start frontend Vite dev server (http://localhost:5173)
ui:
    Set-Location frontend; npm run dev

# Type-check and build frontend for production
build:
    Set-Location frontend; npm run build

# Preview frontend production build
preview:
    Set-Location frontend; npm run preview

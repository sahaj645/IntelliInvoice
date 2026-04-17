#!/usr/bin/env python
"""
Launch script for Invoice Processing AI
Starts all required services for the demo
"""
import os
import subprocess
import sys
import time
import requests
from pathlib import Path

def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get("http://localhost:8000/", timeout=2)
        return response.status_code == 200
    except:
        return False

def main():
    print("🚀 Starting Invoice Processing AI...")
    print()
    
    # Get project root
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    # Start backend
    print("📦 Starting backend API server...")
    backend_cmd = [
        sys.executable, "-m", "uvicorn",
        "src.api.main:app",
        "--host", "0.0.0.0",
        "--port", "8000",
        "--reload"
    ]
    backend_process = subprocess.Popen(backend_cmd)
    
    # Wait for backend to start
    print("⏳ Waiting for backend to start...")
    for i in range(30):
        if check_backend():
            print("✅ Backend is running!")
            break
        time.sleep(1)
    else:
        print("❌ Backend failed to start")
        sys.exit(1)
    
    print()
    print("📊 Starting Streamlit frontend...")
    time.sleep(1)
    
    # Start frontend
    frontend_cmd = [
        sys.executable, "-m", "streamlit", "run",
        "frontend/app.py",
        "--server.port=8501"
    ]
    frontend_process = subprocess.Popen(frontend_cmd)
    
    print()
    print("=" * 60)
    print("🎉 Invoice Processing AI is running!")
    print("=" * 60)
    print()
    print("📍 Frontend (Streamlit):   http://localhost:8501")
    print("📍 Backend API:            http://localhost:8000")
    print("📍 API Docs:               http://localhost:8000/docs")
    print()
    print("Press Ctrl+C to stop all services")
    print()
    print("=" * 60)
    
    try:
        backend_process.wait()
        frontend_process.wait()
    except KeyboardInterrupt:
        print("\n\n⛔ Shutting down services...")
        backend_process.terminate()
        frontend_process.terminate()
        print("✅ All services stopped")

if __name__ == "__main__":
    main()

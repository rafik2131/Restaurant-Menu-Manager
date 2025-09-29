#!/usr/bin/env python3
"""
Simple startup script for the Restaurant Menu Manager Flask application.
This script provides a convenient way to start the application with proper configuration.
"""

import os
import sys
from app import app

if __name__ == '__main__':
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  Warning: .env file not found!")
        print("Please copy .env.example to .env and configure your database settings.")
        print("Example: cp .env.example .env")
        sys.exit(1)
    
    # Start the Flask application
    print("🍽️  Starting Restaurant Menu Manager...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)


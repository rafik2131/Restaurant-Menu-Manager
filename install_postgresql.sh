#!/bin/bash

echo "🐘 PostgreSQL Installation Script for Hospital Management System"
echo "==============================================================="

# Check if running as root
if [ "$EUID" -eq 0 ]; then
    echo "✅ Running with root privileges"
else
    echo "⚠️  This script needs sudo privileges to install PostgreSQL"
    echo "Please run: sudo ./install_postgresql.sh"
    exit 1
fi

echo "🔄 Updating package list..."
apt update

echo "🔄 Installing PostgreSQL and development packages..."
apt install -y postgresql postgresql-contrib python3-dev libpq-dev

echo "🔄 Starting PostgreSQL service..."
systemctl start postgresql
systemctl enable postgresql

echo "🔄 Creating database and user..."
sudo -u postgres psql << EOF
CREATE DATABASE hospital_db;
CREATE USER hospital_user WITH PASSWORD 'hospital_password';
GRANT ALL PRIVILEGES ON DATABASE hospital_db TO hospital_user;
ALTER USER hospital_user CREATEDB;
\q
EOF

echo "✅ PostgreSQL installation completed!"
echo ""
echo "📋 Database Details:"
echo "   Database: hospital_db"
echo "   User: hospital_user"
echo "   Password: hospital_password"
echo "   Host: localhost"
echo "   Port: 5432"
echo ""
echo "🔧 Next steps:"
echo "1. Create .env file: cp .env.example .env"
echo "2. Edit .env with the database credentials above"
echo "3. Install Python dependencies: source venv/bin/activate && pip install -r requirements.txt"
echo "4. Run the application: python3 index.py"
echo ""
echo "🎉 Your Hospital Management System is ready!"

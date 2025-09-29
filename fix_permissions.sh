#!/bin/bash

echo "🔧 Fixing PostgreSQL Database Permissions"
echo "=========================================="

# Fix permissions for hospital_user
sudo -u postgres psql -d hospital_db << EOF
GRANT ALL ON SCHEMA public TO hospital_user;
GRANT CREATE ON SCHEMA public TO hospital_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO hospital_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO hospital_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO hospital_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO hospital_user;
\q
EOF

echo "✅ Database permissions fixed!"
echo "Now you can run: python3 index.py"

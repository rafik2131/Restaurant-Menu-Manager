# Hospital Management System

A comprehensive full-stack web application built with Flask and PostgreSQL for managing hospital operations including patients, doctors, departments, and appointments.

## 🏥 What It Is

The Hospital Management System is a web-based application designed to streamline hospital operations by providing a centralized platform for managing:

- **Patient Records**: Complete patient information, medical history, and contact details
- **Doctor Management**: Doctor profiles, specializations, and department assignments
- **Department Organization**: Hospital departments with location and head doctor information
- **Appointment Scheduling**: Patient-doctor appointment management with status tracking
- **Analytics Dashboard**: Real-time statistics and data visualization

## 🚀 Features

### ✅ Mandatory Features (Implemented)
- **CRUD Operations**: Create, Read, Update, Delete for all entities
- **Pagination**: 6 items per page for better performance
- **Search Functionality**: Search across patient names and other entities
- **Responsive Design**: Mobile-friendly interface using Tailwind CSS
- **Flash Messages**: User feedback for successful operations and errors
- **Form Validation**: Proper error handling and input validation
- **Dashboard**: Statistics page with Chart.js visualizations
- **Database Relationships**: Proper foreign keys with CASCADE delete

### 🎯 Database Design
- **Primary Entities**: Patients, Doctors, Departments, Appointments
- **Secondary Entities**: Patient-Doctor relationships (many-to-many)
- **Foreign Key Constraints**: Proper relationships with CASCADE delete
- **Sample Data**: Pre-populated with 10+ records for each entity

### 📊 Analytics & Visualization
- Patient demographics by gender
- Appointment status distribution
- Doctor distribution across departments
- Real-time statistics dashboard

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Database**: PostgreSQL
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Charts**: Chart.js for data visualization
- **Icons**: Font Awesome
- **Environment**: Python 3.8+

## 📋 Prerequisites

Before running this application, ensure you have:

1. **Python 3.8+** installed
2. **PostgreSQL** database server running
3. **pip** (Python package installer)

## 🚀 How to Run It

### Step 1: Clone and Setup
```bash
# Navigate to the project directory
cd "Hospital Management System"

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Database Setup
```bash
# Create a PostgreSQL database
# Connect to PostgreSQL and run:
CREATE DATABASE hospital_db;

# Or use psql command line:
createdb hospital_db
```

### Step 3: Environment Configuration
```bash
# Copy the environment example file
cp .env.example .env

# Edit .env file with your database credentials:
# DATABASE_URL=postgresql://username:password@localhost:5432/hospital_db
```

### Step 4: Run the Application
```bash
# Start the Flask application
python index.py
```

The application will be available at: `http://localhost:5000`

### Step 5: Access the Application
Open your web browser and navigate to `http://localhost:5000` to access the Hospital Management System.

## 📁 Project Structure

```
Hospital Management System/
├── index.py                 # Main Flask application
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── README.md               # This file
├── templates/              # HTML templates
│   ├── base.html          # Base template with navigation
│   ├── index.html         # Dashboard/Statistics page
│   └── patients/          # Patient-related templates
│       ├── list.html      # Patient listing with pagination
│       ├── create.html    # Add new patient form
│       ├── details.html   # Patient details view
│       └── edit.html      # Edit patient form
├── models/                # Database models
│   ├── __init__.py
│   └── hospital_models.py # SQLAlchemy models
└── database/              # Database configuration
    ├── index.py           # Database initialization
    └── seed/              # Sample data
        └── index.sql      # Database schema and seed data
```

## 🎯 Key Features Explained

### Dashboard
- Real-time statistics showing total patients, doctors, departments, and appointments
- Interactive charts displaying patient demographics and appointment status
- Quick action buttons for common operations

### Patient Management
- Complete CRUD operations for patient records
- Search functionality across patient names
- Pagination for large datasets (6 items per page)
- Detailed patient view with appointment history

### Doctor Management
- Doctor profiles with specialization and department assignments
- Experience tracking and contact information
- Department-based organization

### Appointment System
- Schedule appointments between patients and doctors
- Status tracking (scheduled, completed, cancelled)
- Date and time management

### Responsive Design
- Mobile-friendly interface using Tailwind CSS
- Collapsible navigation for small screens
- Touch-friendly buttons and forms

## 🔧 Configuration

### Database Connection
Update the `DATABASE_URL` in your `.env` file:
```env
DATABASE_URL=postgresql://username:password@localhost:5432/hospital_db
```

### Security
Change the `SECRET_KEY` in production:
```env
SECRET_KEY=your-secure-secret-key-here
```

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure PostgreSQL is running
   - Verify database credentials in `.env` file
   - Check if the database exists

2. **Module Not Found Error**
   - Activate virtual environment
   - Install requirements: `pip install -r requirements.txt`

3. **Port Already in Use**
   - Change the port in `index.py` or kill the process using port 5000

## 📈 Future Enhancements

This application provides a solid foundation for a hospital management system. Potential enhancements include:

- User authentication and role-based access
- Image upload for patient/doctor profiles
- Email notifications for appointments
- Advanced reporting and analytics
- API endpoints for mobile app integration
- Real-time notifications using WebSockets

## 🤝 Contributing

This project was built for a hackathon. Feel free to fork and enhance it for your own needs!

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ for the Hackathon** 🚀

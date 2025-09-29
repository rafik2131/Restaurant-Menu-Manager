from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def init_database(app):
    """Initialize database with the Flask app"""
    db.init_app(app)
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")
        
        # Check if data already exists
        from models.hospital_models import Patient, Doctor, Department, Appointment, PatientDoctor
        
        if Patient.query.count() == 0:
            seed_database()
            print("Database seeded with sample data!")

def seed_database():
    """Seed the database with sample data"""
    from models.hospital_models import Patient, Doctor, Department, Appointment, PatientDoctor
    from datetime import date, time, datetime
    
    # Create departments
    departments = [
        Department(name='Cardiology', description='Heart and cardiovascular diseases', location='Floor 1, Wing A'),
        Department(name='Neurology', description='Brain and nervous system disorders', location='Floor 2, Wing B'),
        Department(name='Orthopedics', description='Bone, joint, and muscle conditions', location='Floor 1, Wing C'),
        Department(name='Pediatrics', description='Medical care for infants, children, and adolescents', location='Floor 3, Wing A'),
        Department(name='Emergency', description='Emergency medical care', location='Ground Floor, Main Entrance'),
        Department(name='Surgery', description='Surgical procedures', location='Floor 2, Wing A'),
        Department(name='Dermatology', description='Skin, hair, and nail conditions', location='Floor 1, Wing D'),
        Department(name='Psychiatry', description='Mental health and behavioral disorders', location='Floor 3, Wing B'),
        Department(name='Radiology', description='Medical imaging and diagnostics', location='Ground Floor, Wing B'),
        Department(name='Oncology', description='Cancer treatment and care', location='Floor 2, Wing C')
    ]
    
    for dept in departments:
        db.session.add(dept)
    db.session.commit()
    
    # Create doctors
    doctors = [
        Doctor(name='Dr. Sarah Johnson', specialization='Cardiologist', phone='555-0101', email='sarah.johnson@hospital.com', experience_years=15, department_id=1),
        Doctor(name='Dr. Michael Chen', specialization='Neurologist', phone='555-0102', email='michael.chen@hospital.com', experience_years=12, department_id=2),
        Doctor(name='Dr. Emily Rodriguez', specialization='Orthopedic Surgeon', phone='555-0103', email='emily.rodriguez@hospital.com', experience_years=18, department_id=3),
        Doctor(name='Dr. David Kim', specialization='Pediatrician', phone='555-0104', email='david.kim@hospital.com', experience_years=10, department_id=4),
        Doctor(name='Dr. Lisa Thompson', specialization='Emergency Medicine', phone='555-0105', email='lisa.thompson@hospital.com', experience_years=8, department_id=5),
        Doctor(name='Dr. Robert Wilson', specialization='General Surgeon', phone='555-0106', email='robert.wilson@hospital.com', experience_years=20, department_id=6),
        Doctor(name='Dr. Amanda Davis', specialization='Dermatologist', phone='555-0107', email='amanda.davis@hospital.com', experience_years=14, department_id=7),
        Doctor(name='Dr. James Brown', specialization='Psychiatrist', phone='555-0108', email='james.brown@hospital.com', experience_years=16, department_id=8),
        Doctor(name='Dr. Maria Garcia', specialization='Radiologist', phone='555-0109', email='maria.garcia@hospital.com', experience_years=11, department_id=9),
        Doctor(name='Dr. Kevin Lee', specialization='Oncologist', phone='555-0110', email='kevin.lee@hospital.com', experience_years=13, department_id=10)
    ]
    
    for doctor in doctors:
        db.session.add(doctor)
    db.session.commit()
    
    # Update department head doctors
    dept1 = Department.query.get(1)
    dept1.head_doctor_id = 1
    dept2 = Department.query.get(2)
    dept2.head_doctor_id = 2
    dept3 = Department.query.get(3)
    dept3.head_doctor_id = 3
    dept4 = Department.query.get(4)
    dept4.head_doctor_id = 4
    dept5 = Department.query.get(5)
    dept5.head_doctor_id = 5
    
    db.session.commit()
    
    # Create patients
    patients = [
        Patient(name='John Smith', age=45, gender='Male', phone='555-1001', email='john.smith@email.com', address='123 Main St, City, State', medical_history='Hypertension, Diabetes'),
        Patient(name='Jane Doe', age=32, gender='Female', phone='555-1002', email='jane.doe@email.com', address='456 Oak Ave, City, State', medical_history='Asthma'),
        Patient(name='Bob Johnson', age=67, gender='Male', phone='555-1003', email='bob.johnson@email.com', address='789 Pine St, City, State', medical_history='Heart disease, High cholesterol'),
        Patient(name='Alice Williams', age=28, gender='Female', phone='555-1004', email='alice.williams@email.com', address='321 Elm St, City, State', medical_history='Migraines'),
        Patient(name='Charlie Brown', age=55, gender='Male', phone='555-1005', email='charlie.brown@email.com', address='654 Maple Ave, City, State', medical_history='Arthritis'),
        Patient(name='Diana Prince', age=41, gender='Female', phone='555-1006', email='diana.prince@email.com', address='987 Cedar St, City, State', medical_history='Anxiety disorder'),
        Patient(name='Ethan Hunt', age=38, gender='Male', phone='555-1007', email='ethan.hunt@email.com', address='147 Birch Ave, City, State', medical_history='Sports injuries'),
        Patient(name='Fiona Green', age=29, gender='Female', phone='555-1008', email='fiona.green@email.com', address='258 Willow St, City, State', medical_history='Allergies'),
        Patient(name='George Lucas', age=72, gender='Male', phone='555-1009', email='george.lucas@email.com', address='369 Spruce Ave, City, State', medical_history='Cancer survivor'),
        Patient(name='Hannah Montana', age=35, gender='Female', phone='555-1010', email='hannah.montana@email.com', address='741 Ash St, City, State', medical_history='Depression')
    ]
    
    for patient in patients:
        db.session.add(patient)
    db.session.commit()
    
    # Create appointments
    appointments = [
        Appointment(patient_id=1, doctor_id=1, appointment_date=date.today(), appointment_time=time(9, 0), reason='Regular checkup', status='scheduled'),
        Appointment(patient_id=2, doctor_id=4, appointment_date=date.today(), appointment_time=time(10, 30), reason='Child vaccination', status='scheduled'),
        Appointment(patient_id=3, doctor_id=1, appointment_date=date.today(), appointment_time=time(14, 0), reason='Heart condition follow-up', status='completed'),
        Appointment(patient_id=4, doctor_id=2, appointment_date=date.today(), appointment_time=time(11, 0), reason='Migraine consultation', status='scheduled'),
        Appointment(patient_id=5, doctor_id=3, appointment_date=date.today(), appointment_time=time(15, 30), reason='Knee pain evaluation', status='scheduled'),
        Appointment(patient_id=6, doctor_id=8, appointment_date=date.today(), appointment_time=time(16, 0), reason='Therapy session', status='completed'),
        Appointment(patient_id=7, doctor_id=3, appointment_date=date.today(), appointment_time=time(8, 30), reason='Sports injury treatment', status='cancelled'),
        Appointment(patient_id=8, doctor_id=7, appointment_date=date.today(), appointment_time=time(13, 0), reason='Skin condition check', status='scheduled'),
        Appointment(patient_id=9, doctor_id=10, appointment_date=date.today(), appointment_time=time(17, 0), reason='Cancer follow-up', status='scheduled'),
        Appointment(patient_id=10, doctor_id=8, appointment_date=date.today(), appointment_time=time(12, 0), reason='Mental health consultation', status='completed')
    ]
    
    for appointment in appointments:
        db.session.add(appointment)
    db.session.commit()
    
    # Create patient-doctor relationships
    patient_doctors = [
        PatientDoctor(patient_id=1, doctor_id=1, notes='Primary cardiologist'),
        PatientDoctor(patient_id=2, doctor_id=4, notes='Pediatric care'),
        PatientDoctor(patient_id=3, doctor_id=1, notes='Cardiac patient'),
        PatientDoctor(patient_id=4, doctor_id=2, notes='Neurological consultation'),
        PatientDoctor(patient_id=5, doctor_id=3, notes='Orthopedic care'),
        PatientDoctor(patient_id=6, doctor_id=8, notes='Psychiatric care'),
        PatientDoctor(patient_id=7, doctor_id=3, notes='Sports medicine'),
        PatientDoctor(patient_id=8, doctor_id=7, notes='Dermatology care'),
        PatientDoctor(patient_id=9, doctor_id=10, notes='Oncology care'),
        PatientDoctor(patient_id=10, doctor_id=8, notes='Mental health care')
    ]
    
    for pd in patient_doctors:
        db.session.add(pd)
    db.session.commit()

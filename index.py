from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date, time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Database configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://username:password@localhost/hospital_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define models here to avoid circular imports
class Patient(db.Model):
    """Patient model representing hospital patients"""
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=True)
    address = db.Column(db.Text, nullable=True)
    medical_history = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    appointments = db.relationship('Appointment', backref='patient', lazy=True, cascade='all, delete-orphan')
    doctors = db.relationship('PatientDoctor', backref='patient', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Patient {self.name}>'

class Doctor(db.Model):
    """Doctor model representing hospital doctors"""
    __tablename__ = 'doctors'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=True)
    experience_years = db.Column(db.Integer, nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    department = db.relationship('Department', backref='doctors', foreign_keys=[department_id])
    appointments = db.relationship('Appointment', backref='doctor', lazy=True, cascade='all, delete-orphan')
    patients = db.relationship('PatientDoctor', backref='doctor', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Doctor {self.name}>'

class Department(db.Model):
    """Department model representing hospital departments"""
    __tablename__ = 'departments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    location = db.Column(db.String(100), nullable=True)
    head_doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    head_doctor = db.relationship('Doctor', foreign_keys=[head_doctor_id], overlaps="doctors")
    
    def __repr__(self):
        return f'<Department {self.name}>'

class Appointment(db.Model):
    """Appointment model representing patient appointments"""
    __tablename__ = 'appointments'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    reason = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default='scheduled', nullable=False)  # scheduled, completed, cancelled
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Appointment {self.id}: {self.patient.name} with {self.doctor.name}>'

class PatientDoctor(db.Model):
    """Many-to-many relationship between patients and doctors"""
    __tablename__ = 'patient_doctors'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    assigned_date = db.Column(db.Date, default=date.today)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Unique constraint to prevent duplicate assignments
    __table_args__ = (db.UniqueConstraint('patient_id', 'doctor_id', name='unique_patient_doctor'),)
    
    def __repr__(self):
        return f'<PatientDoctor {self.patient.name} - {self.doctor.name}>'

# Routes
@app.route('/')
def index():
    """Dashboard with statistics"""
    stats = {
        'total_patients': Patient.query.count(),
        'total_doctors': Doctor.query.count(),
        'total_departments': Department.query.count(),
        'total_appointments': Appointment.query.count(),
        'today_appointments': Appointment.query.filter_by(appointment_date=date.today()).count()
    }
    return render_template('index.html', stats=stats)

@app.route('/patients')
def patients():
    """List all patients with pagination and search"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Patient.query
    if search:
        query = query.filter(Patient.name.ilike(f'%{search}%'))
    
    patients = query.paginate(
        page=page, per_page=6, error_out=False
    )
    return render_template('patients/list.html', patients=patients, search=search)

@app.route('/patients/create', methods=['GET', 'POST'])
def create_patient():
    """Create a new patient"""
    if request.method == 'POST':
        try:
            patient = Patient(
                name=request.form['name'],
                age=int(request.form['age']),
                gender=request.form['gender'],
                phone=request.form['phone'],
                email=request.form['email'],
                address=request.form['address'],
                medical_history=request.form.get('medical_history', '')
            )
            db.session.add(patient)
            db.session.commit()
            flash('Patient created successfully!', 'success')
            return redirect(url_for('patients'))
        except Exception as e:
            flash(f'Error creating patient: {str(e)}', 'error')
    
    return render_template('patients/create.html')

@app.route('/patients/<int:id>')
def patient_details(id):
    """View patient details"""
    patient = Patient.query.get_or_404(id)
    appointments = Appointment.query.filter_by(patient_id=id).all()
    doctors = PatientDoctor.query.filter_by(patient_id=id).join(Doctor).all()
    return render_template('patients/details.html', patient=patient, appointments=appointments, doctors=doctors)

@app.route('/patients/<int:id>/edit', methods=['GET', 'POST'])
def edit_patient(id):
    """Edit patient information"""
    patient = Patient.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            patient.name = request.form['name']
            patient.age = int(request.form['age'])
            patient.gender = request.form['gender']
            patient.phone = request.form['phone']
            patient.email = request.form['email']
            patient.address = request.form['address']
            patient.medical_history = request.form.get('medical_history', '')
            
            db.session.commit()
            flash('Patient updated successfully!', 'success')
            return redirect(url_for('patient_details', id=id))
        except Exception as e:
            flash(f'Error updating patient: {str(e)}', 'error')
    
    return render_template('patients/edit.html', patient=patient)

@app.route('/patients/<int:id>/delete', methods=['POST'])
def delete_patient(id):
    """Delete a patient"""
    patient = Patient.query.get_or_404(id)
    try:
        db.session.delete(patient)
        db.session.commit()
        flash('Patient deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting patient: {str(e)}', 'error')
    
    return redirect(url_for('patients'))

# Doctor routes
@app.route('/doctors')
def doctors():
    """List all doctors with pagination and search"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Doctor.query
    if search:
        query = query.filter(Doctor.name.ilike(f'%{search}%'))
    
    doctors = query.paginate(
        page=page, per_page=6, error_out=False
    )
    return render_template('doctors/list.html', doctors=doctors, search=search)

@app.route('/doctors/create', methods=['GET', 'POST'])
def create_doctor():
    """Create a new doctor"""
    if request.method == 'POST':
        try:
            doctor = Doctor(
                name=request.form['name'],
                specialization=request.form['specialization'],
                phone=request.form['phone'],
                email=request.form['email'],
                experience_years=int(request.form['experience_years']),
                department_id=int(request.form['department_id'])
            )
            db.session.add(doctor)
            db.session.commit()
            flash('Doctor created successfully!', 'success')
            return redirect(url_for('doctors'))
        except Exception as e:
            flash(f'Error creating doctor: {str(e)}', 'error')
    
    departments = Department.query.all()
    return render_template('doctors/create.html', departments=departments)

@app.route('/doctors/<int:id>')
def doctor_details(id):
    """View doctor details"""
    doctor = Doctor.query.get_or_404(id)
    appointments = Appointment.query.filter_by(doctor_id=id).all()
    patients = PatientDoctor.query.filter_by(doctor_id=id).join(Patient).all()
    return render_template('doctors/details.html', doctor=doctor, appointments=appointments, patients=patients)

@app.route('/doctors/<int:id>/edit', methods=['GET', 'POST'])
def edit_doctor(id):
    """Edit doctor information"""
    doctor = Doctor.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            doctor.name = request.form['name']
            doctor.specialization = request.form['specialization']
            doctor.phone = request.form['phone']
            doctor.email = request.form['email']
            doctor.experience_years = int(request.form['experience_years'])
            doctor.department_id = int(request.form['department_id'])
            
            db.session.commit()
            flash('Doctor updated successfully!', 'success')
            return redirect(url_for('doctor_details', id=id))
        except Exception as e:
            flash(f'Error updating doctor: {str(e)}', 'error')
    
    departments = Department.query.all()
    return render_template('doctors/edit.html', doctor=doctor, departments=departments)

@app.route('/doctors/<int:id>/delete', methods=['POST'])
def delete_doctor(id):
    """Delete a doctor"""
    doctor = Doctor.query.get_or_404(id)
    try:
        db.session.delete(doctor)
        db.session.commit()
        flash('Doctor deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting doctor: {str(e)}', 'error')
    
    return redirect(url_for('doctors'))

# Department routes
@app.route('/departments')
def departments():
    """List all departments with pagination and search"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Department.query
    if search:
        query = query.filter(Department.name.ilike(f'%{search}%'))
    
    departments = query.paginate(
        page=page, per_page=6, error_out=False
    )
    return render_template('departments/list.html', departments=departments, search=search)

@app.route('/departments/create', methods=['GET', 'POST'])
def create_department():
    """Create a new department"""
    if request.method == 'POST':
        try:
            department = Department(
                name=request.form['name'],
                description=request.form['description'],
                location=request.form['location'],
                head_doctor_id=int(request.form['head_doctor_id']) if request.form['head_doctor_id'] else None
            )
            db.session.add(department)
            db.session.commit()
            flash('Department created successfully!', 'success')
            return redirect(url_for('departments'))
        except Exception as e:
            flash(f'Error creating department: {str(e)}', 'error')
    
    doctors = Doctor.query.all()
    return render_template('departments/create.html', doctors=doctors)

@app.route('/departments/<int:id>')
def department_details(id):
    """View department details"""
    department = Department.query.get_or_404(id)
    doctors = Doctor.query.filter_by(department_id=id).all()
    return render_template('departments/details.html', department=department, doctors=doctors)

@app.route('/departments/<int:id>/edit', methods=['GET', 'POST'])
def edit_department(id):
    """Edit department information"""
    department = Department.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            department.name = request.form['name']
            department.description = request.form['description']
            department.location = request.form['location']
            department.head_doctor_id = int(request.form['head_doctor_id']) if request.form['head_doctor_id'] else None
            
            db.session.commit()
            flash('Department updated successfully!', 'success')
            return redirect(url_for('department_details', id=id))
        except Exception as e:
            flash(f'Error updating department: {str(e)}', 'error')
    
    doctors = Doctor.query.all()
    return render_template('departments/edit.html', department=department, doctors=doctors)

@app.route('/departments/<int:id>/delete', methods=['POST'])
def delete_department(id):
    """Delete a department"""
    department = Department.query.get_or_404(id)
    try:
        db.session.delete(department)
        db.session.commit()
        flash('Department deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting department: {str(e)}', 'error')
    
    return redirect(url_for('departments'))

# Appointment routes
@app.route('/appointments')
def appointments():
    """List all appointments with pagination and search"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Appointment.query
    if search:
        query = query.join(Patient).filter(Patient.name.ilike(f'%{search}%'))
    
    appointments = query.paginate(
        page=page, per_page=6, error_out=False
    )
    return render_template('appointments/list.html', appointments=appointments, search=search)

@app.route('/appointments/create', methods=['GET', 'POST'])
def create_appointment():
    """Create a new appointment"""
    if request.method == 'POST':
        try:
            appointment = Appointment(
                patient_id=int(request.form['patient_id']),
                doctor_id=int(request.form['doctor_id']),
                appointment_date=datetime.strptime(request.form['appointment_date'], '%Y-%m-%d').date(),
                appointment_time=datetime.strptime(request.form['appointment_time'], '%H:%M').time(),
                reason=request.form['reason'],
                status=request.form.get('status', 'scheduled')
            )
            db.session.add(appointment)
            db.session.commit()
            flash('Appointment created successfully!', 'success')
            return redirect(url_for('appointments'))
        except Exception as e:
            flash(f'Error creating appointment: {str(e)}', 'error')
    
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    return render_template('appointments/create.html', patients=patients, doctors=doctors)

@app.route('/appointments/<int:id>')
def appointment_details(id):
    """View appointment details"""
    appointment = Appointment.query.get_or_404(id)
    return render_template('appointments/details.html', appointment=appointment)

@app.route('/appointments/<int:id>/edit', methods=['GET', 'POST'])
def edit_appointment(id):
    """Edit appointment information"""
    appointment = Appointment.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            appointment.patient_id = int(request.form['patient_id'])
            appointment.doctor_id = int(request.form['doctor_id'])
            appointment.appointment_date = datetime.strptime(request.form['appointment_date'], '%Y-%m-%d').date()
            appointment.appointment_time = datetime.strptime(request.form['appointment_time'], '%H:%M').time()
            appointment.reason = request.form['reason']
            appointment.status = request.form['status']
            
            db.session.commit()
            flash('Appointment updated successfully!', 'success')
            return redirect(url_for('appointment_details', id=id))
        except Exception as e:
            flash(f'Error updating appointment: {str(e)}', 'error')
    
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    return render_template('appointments/edit.html', appointment=appointment, patients=patients, doctors=doctors)

@app.route('/appointments/<int:id>/delete', methods=['POST'])
def delete_appointment(id):
    """Delete an appointment"""
    appointment = Appointment.query.get_or_404(id)
    try:
        db.session.delete(appointment)
        db.session.commit()
        flash('Appointment deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting appointment: {str(e)}', 'error')
    
    return redirect(url_for('appointments'))

# API routes for dashboard charts
@app.route('/api/stats')
def api_stats():
    """API endpoint for dashboard statistics"""
    try:
        # Patients by gender - convert Row objects to lists
        patients_by_gender = db.session.query(Patient.gender, db.func.count(Patient.id)).group_by(Patient.gender).all()
        patients_by_gender = [[row[0], row[1]] for row in patients_by_gender]
        
        # Appointments by status - convert Row objects to lists
        appointments_by_status = db.session.query(Appointment.status, db.func.count(Appointment.id)).group_by(Appointment.status).all()
        appointments_by_status = [[row[0], row[1]] for row in appointments_by_status]
        
        # Doctors by department - using a simpler approach
        dept_doctor_counts = []
        departments = Department.query.all()
        for dept in departments:
            doctor_count = Doctor.query.filter_by(department_id=dept.id).count()
            dept_doctor_counts.append([dept.name, doctor_count])
        
        stats = {
            'patients_by_gender': patients_by_gender,
            'appointments_by_status': appointments_by_status,
            'doctors_by_department': dept_doctor_counts
        }
        return jsonify(stats)
    except Exception as e:
        print(f"API Error: {e}")  # Debug print
        import traceback
        traceback.print_exc()
        # Return empty data if there's an error
        return jsonify({
            'patients_by_gender': [],
            'appointments_by_status': [],
            'doctors_by_department': []
        })

def seed_database():
    """Seed the database with sample data"""
    # Check if data already exists
    if Patient.query.count() > 0:
        return
    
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
    
    print("Database seeded with sample data!")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        seed_database()
    app.run(debug=True)

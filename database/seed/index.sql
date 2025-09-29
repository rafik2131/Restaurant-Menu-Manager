-- Hospital Management System Database Schema
-- This file contains the SQL schema for reference
-- The actual database is created and managed by SQLAlchemy

-- Create database (run this manually in PostgreSQL)
-- CREATE DATABASE hospital_db;

-- The following tables will be created automatically by SQLAlchemy:
-- - patients
-- - doctors  
-- - departments
-- - appointments
-- - patient_doctors

-- Sample data is inserted automatically when the Flask app runs for the first time
-- No manual SQL execution is required - everything is handled by the Python application

-- Database will be populated with:
-- - 10 departments (Cardiology, Neurology, Orthopedics, etc.)
-- - 10 doctors (one for each department)
-- - 10 patients with diverse demographics
-- - 10 appointments with various statuses
-- - Patient-doctor relationships

-- To reset the database:
-- 1. Drop the database: DROP DATABASE hospital_db;
-- 2. Recreate: CREATE DATABASE hospital_db;
-- 3. Run the Flask app again to recreate tables and seed data

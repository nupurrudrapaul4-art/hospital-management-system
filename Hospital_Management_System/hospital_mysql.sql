-- HOSPITAL MANAGEMENT SYSTEM : MySQL commands
DROP DATABASE IF EXISTS hospital;
CREATE DATABASE hospital;
USE hospital;

CREATE TABLE patients (
    PatientID INT PRIMARY KEY,
    Name VARCHAR(30),
    Age INT,
    Gender VARCHAR(6),
    Blood VARCHAR(3),
    City VARCHAR(20),
    Disease VARCHAR(20),
    Status VARCHAR(12)
);

CREATE TABLE doctors (
    DoctorID INT PRIMARY KEY,
    DoctorName VARCHAR(25),
    Department VARCHAR(20),
    Qualification VARCHAR(12),
    Experience INT,
    Fee INT
);

CREATE TABLE appointments (
    AppointmentID INT PRIMARY KEY,
    PatientID INT,
    DoctorID INT,
    ApptDate DATE,
    Status VARCHAR(10)
);

INSERT INTO patients VALUES
(1, 'Rahul Das', 34, 'Male', 'B+', 'Agartala', 'Fever', 'OPD'),
(2, 'Sneha Debnath', 28, 'Female', 'O+', 'Udaipur', 'Migraine', 'OPD'),
(3, 'Arjun Saha', 45, 'Male', 'A+', 'Agartala', 'Hypertension', 'Admitted'),
(4, 'Priya Majumder', 52, 'Female', 'AB+', 'Dharmanagar', 'Diabetes', 'Admitted'),
(5, 'Subrata Roy', 61, 'Male', 'O-', 'Kailashahar', 'Heart Disease', 'Admitted'),
(6, 'Anita Chakraborty', 39, 'Female', 'B-', 'Agartala', 'Asthma', 'OPD'),
(7, 'Debashis Nath', 23, 'Male', 'A-', 'Belonia', 'Fracture', 'Discharged'),
(8, 'Moumita Paul', 31, 'Female', 'O+', 'Agartala', 'Typhoid', 'Discharged'),
(9, 'Kaushik Bhowmik', 8, 'Male', 'B+', 'Udaipur', 'Viral Fever', 'OPD'),
(10, 'Ritu Sen', 6, 'Female', 'A+', 'Agartala', 'Cold and Cough', 'OPD'),
(11, 'Tapan Sarkar', 67, 'Male', 'AB-', 'Teliamura', 'Arthritis', 'OPD'),
(12, 'Sima Deb', 49, 'Female', 'O+', 'Ambassa', 'Thyroid', 'OPD'),
(13, 'Biplab Ghosh', 55, 'Male', 'B+', 'Agartala', 'Kidney Stone', 'Admitted'),
(14, 'Nandini Acharjee', 26, 'Female', 'A+', 'Sonamura', 'Pregnancy Care', 'OPD'),
(15, 'Ankur Dhar', 18, 'Male', 'O+', 'Agartala', 'Dengue', 'Admitted'),
(16, 'Pooja Biswas', 36, 'Female', 'B+', 'Dharmanagar', 'Skin Allergy', 'OPD'),
(17, 'Manoj Kar', 72, 'Male', 'O+', 'Kailashahar', 'Cataract', 'Discharged'),
(18, 'Rina Roy', 44, 'Female', 'AB+', 'Udaipur', 'Back Pain', 'OPD'),
(19, 'Sourav Dey', 30, 'Male', 'A-', 'Belonia', 'Appendicitis', 'Discharged'),
(20, 'Tanmoy Shil', 14, 'Male', 'B-', 'Agartala', 'Tonsillitis', 'OPD');

INSERT INTO doctors VALUES
(1, 'Dr. Anil Sharma', 'General Medicine', 'MBBS MD', 15, 500),
(2, 'Dr. Meera Nair', 'Cardiology', 'MBBS DM', 12, 900),
(3, 'Dr. Rohit Verma', 'Orthopaedics', 'MBBS MS', 10, 700),
(4, 'Dr. Sunita Rao', 'Paediatrics', 'MBBS DCH', 8, 600),
(5, 'Dr. Kavita Iyer', 'Gynaecology', 'MBBS MD', 14, 800),
(6, 'Dr. Imran Khan', 'Neurology', 'MBBS DM', 11, 1000),
(7, 'Dr. Alok Banerjee', 'Dermatology', 'MBBS MD', 7, 600),
(8, 'Dr. Shreya Pal', 'ENT', 'MBBS MS', 9, 650);

INSERT INTO appointments VALUES
(1, 1, 1, '2026-11-23', 'Completed'),
(2, 2, 6, '2026-11-23', 'Completed'),
(3, 9, 4, '2026-11-23', 'Completed'),
(4, 3, 2, '2026-11-24', 'Completed'),
(5, 4, 1, '2026-11-24', 'Completed'),
(6, 5, 2, '2026-11-25', 'Completed'),
(7, 6, 1, '2026-11-25', 'Completed'),
(8, 10, 4, '2026-11-25', 'Completed'),
(9, 12, 1, '2026-11-25', 'Completed'),
(10, 7, 3, '2026-11-26', 'Completed'),
(11, 8, 1, '2026-11-26', 'Completed'),
(12, 11, 3, '2026-11-26', 'Completed'),
(13, 9, 4, '2026-11-27', 'Completed'),
(14, 10, 4, '2026-11-27', 'Completed'),
(15, 11, 3, '2026-11-30', 'Completed'),
(16, 12, 1, '2026-11-30', 'Completed'),
(17, 13, 1, '2026-11-30', 'Completed'),
(18, 14, 5, '2026-11-30', 'Completed'),
(19, 16, 7, '2026-11-30', 'Completed'),
(20, 13, 1, '2026-12-01', 'Completed'),
(21, 14, 5, '2026-12-01', 'Completed'),
(22, 15, 1, '2026-12-01', 'Completed'),
(23, 16, 7, '2026-12-02', 'Completed'),
(24, 17, 8, '2026-12-02', 'Completed'),
(25, 19, 1, '2026-12-02', 'Completed'),
(26, 11, 3, '2026-12-02', 'Completed'),
(27, 18, 3, '2026-12-03', 'Cancelled'),
(28, 20, 8, '2026-12-03', 'Completed'),
(29, 19, 1, '2026-12-04', 'Completed'),
(30, 20, 8, '2026-12-04', 'Completed'),
(31, 8, 1, '2026-12-04', 'Completed'),
(32, 1, 1, '2026-12-07', 'Completed'),
(33, 3, 2, '2026-12-07', 'Completed'),
(34, 6, 1, '2026-12-07', 'Completed'),
(35, 9, 4, '2026-12-07', 'Completed'),
(36, 6, 1, '2026-12-08', 'Completed'),
(37, 9, 4, '2026-12-08', 'Completed'),
(38, 15, 1, '2026-12-08', 'Completed'),
(39, 14, 5, '2026-12-09', 'Completed'),
(40, 4, 1, '2026-12-09', 'Completed'),
(41, 2, 6, '2026-12-10', 'Completed'),
(42, 5, 2, '2026-12-10', 'Completed'),
(43, 12, 1, '2026-12-10', 'Completed'),
(44, 12, 1, '2026-12-11', 'Cancelled'),
(45, 16, 7, '2026-12-11', 'Completed'),
(46, 10, 4, '2026-12-12', 'Scheduled'),
(47, 17, 8, '2026-12-12', 'Scheduled'),
(48, 18, 3, '2026-12-14', 'Scheduled'),
(49, 5, 2, '2026-12-15', 'Scheduled'),
(50, 1, 1, '2026-12-15', 'Scheduled'),
(51, 8, 1, '2026-12-15', 'Scheduled');


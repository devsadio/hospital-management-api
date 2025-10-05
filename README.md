# Hospital Management API

This project is a simple REST API for managing a hospital's operations, including user management, patient records, doctor profiles, staff management, appointments, and medical records.

## Features

- User authentication and management
- Patient registration and management
- Doctor profiles and specialties
- Staff roles and management
- Appointment scheduling
- Medical records management

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd hospital-management-api
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the migrations to set up the database:
   ```
   python manage.py migrate
   ```

2. Create a superuser to access the admin panel:
   ```
   python manage.py createsuperuser
   ```

3. Start the development server:
   ```
   python manage.py runserver
   ```

4. Access the API at `http://127.0.0.1:8000/`.

## API Endpoints

- **Users**
  - `/api/users/` - List all users or create a new user
  - `/api/users/<id>/` - Retrieve, update, or delete a user

- **Patients**
  - `/api/patients/` - List all patients or create a new patient
  - `/api/patients/<id>/` - Retrieve, update, or delete a patient

- **Doctors**
  - `/api/doctors/` - List all doctors or create a new doctor
  - `/api/doctors/<id>/` - Retrieve, update, or delete a doctor

- **Staff**
  - `/api/staff/` - List all staff or create a new staff member
  - `/api/staff/<id>/` - Retrieve, update, or delete a staff member

- **Appointments**
  - `/api/appointments/` - List all appointments or create a new appointment
  - `/api/appointments/<id>/` - Retrieve, update, or delete an appointment

- **Medical Records**
  - `/api/medical_records/` - List all medical records or create a new record
  - `/api/medical_records/<id>/` - Retrieve, update, or delete a medical record

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
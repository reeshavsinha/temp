# Educational Platform (eduPlatform)

A comprehensive Learning Management System (LMS) built with Django, designed for educational institutions to manage courses, students, lecturers, and academic activities.

![Django LMS](https://img.shields.io/badge/Django-4.2+-green.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🚀 Features

### Core Functionality
- **User Management**: Separate roles for Administrators, Lecturers, and Students
- **Course Management**: Create and manage programs, courses, and course allocations
- **Student Enrollment**: Course registration and enrollment system
- **Quiz System**: Create and manage quizzes, assignments, and exams
- **Grade Management**: Track student grades, GPA, and CGPA calculations
- **PDF Generation**: Generate reports, registration forms, and result sheets
- **Activity Logging**: Track all system activities and changes
- **Admin Dashboard**: Comprehensive dashboard with statistics and analytics

### Admin Features
- **Password Management**: Admins can reset passwords for any user
- **User CRUD Operations**: Full create, read, update, delete for users
- **Course Allocation**: Assign courses to lecturers
- **Session & Semester Management**: Manage academic sessions and semesters
- **Data Management**: Sample data generation commands for testing

## 🛠️ Technologies Used

### Backend
- **Django 4.2+**: High-level Python web framework
- **Django REST Framework 3.14.0**: For building RESTful APIs
- **Python 3.8+**: Programming language

### Frontend
- **Bootstrap 5.3.2**: CSS framework for responsive design
- **jQuery 3.7.1**: JavaScript library
- **Font Awesome 6.5.1**: Icon library
- **Chart.js**: For data visualization and charts

### Database
- **SQLite**: Default database (can be configured for PostgreSQL, MySQL, etc.)

### Additional Libraries
- **Pillow**: Image processing
- **django-crispy-forms**: Form rendering with Bootstrap
- **django-filter**: Advanced filtering and search
- **reportlab & xhtml2pdf**: PDF generation
- **django-jet-reboot**: Enhanced admin interface
- **whitenoise**: Static file serving
- **python-decouple**: Environment variable management
- **stripe & gopay**: Payment processing

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning the repository)
- Virtual environment (recommended)

## 🔧 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/redefinitin/educational-platform.git
cd educational-platform
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Install all required packages
pip install -r requirements/base.txt

# Or for local development:
pip install -r requirements/local.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root (optional, defaults are provided):

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
STUDENT_ID_PREFIX=ugr
LECTURER_ID_PREFIX=lec
```

### 5. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 7. Collect Static Files

```bash
python manage.py collectstatic
```

### 8. (Optional) Add Sample Data

To populate the database with sample data for testing:

```bash
python manage.py add_sample_data
```

This will create:
- 5 Programs
- 15 Courses
- 5 Lecturers
- 10 Students
- Course allocations and enrollments

To set test passwords for easy login:
```bash
python manage.py set_test_passwords
```

See `TEST_CREDENTIALS.md` for test account credentials.

## 🚀 Running the Application

### Development Server

```bash
# Activate virtual environment (if not already activated)
source venv/bin/activate

# Run the development server
python manage.py runserver
```

The application will be available at:
- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **API Endpoints**: http://127.0.0.1:8000/api/

### Using a Different Port

If port 8000 is already in use:

```bash
python manage.py runserver 8001
```

## 📁 Project Structure

```
educational-platform/
├── accounts/          # User management (students, lecturers, admins)
├── core/             # Core functionality (sessions, semesters, news)
├── course/            # Course and program management
├── quiz/              # Quiz and exam system
├── result/            # Grade and result management
├── payments/          # Payment processing
├── search/            # Search functionality
├── config/            # Django settings and configuration
├── templates/         # HTML templates
├── static/            # Static files (CSS, JS, images)
├── media/             # User-uploaded files
├── locale/            # Translation files
├── scripts/           # Utility scripts
└── requirements/      # Python dependencies
```

## 🎯 How It Works

### User Roles & Permissions

1. **Administrator (Superuser)**
   - Full system access
   - Can manage all users, courses, and settings
   - Can reset passwords for any user
   - Access to admin dashboard and analytics

2. **Lecturer**
   - Can view assigned courses
   - Can create and manage quizzes
   - Can grade student assignments and exams
   - Can upload course materials

3. **Student**
   - Can view enrolled courses
   - Can register for courses
   - Can take quizzes and exams
   - Can view grades and results

### Key Workflows

#### Course Management
1. Admin creates **Programs** (e.g., Computer Science, Engineering)
2. Admin creates **Courses** under each program
3. Admin allocates courses to **Lecturers**
4. Students enroll in courses during registration period
5. Lecturers upload materials and create quizzes
6. Students take quizzes and get graded
7. System calculates GPA and CGPA automatically

#### Password Management
- Only administrators can reset user passwords
- Password reset button appears only for superusers in edit pages
- New passwords are generated and displayed in success messages
- Email notifications sent (if email is configured)

## 🛠️ Management Commands

### Add Sample Data
```bash
python manage.py add_sample_data
```

### Set Test Passwords
```bash
# Set default test passwords (lecturer123, student123)
python manage.py set_test_passwords

# Or customize passwords
python manage.py set_test_passwords --lecturer-password LECT_PASS --student-password STU_PASS
```

### List All Credentials
```bash
python manage.py list_credentials
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Database Operations
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migration status
python manage.py showmigrations
```

## 🧪 Testing

### Test Credentials

After running `add_sample_data` and `set_test_passwords`:

**Admin:**
- Username: `testadmin` (or your created superuser)
- Password: (your admin password)

**Lecturers:**
- Usernames: `lec-2025-1` through `lec-2025-5`
- Password: `lecturer123`

**Students:**
- Usernames: `ugr-2025-1` through `ugr-2025-11`
- Password: `student123`

See `TEST_CREDENTIALS.md` for complete list.

## 📚 API Documentation

The project includes REST API endpoints. Access the API at:
- Base URL: `http://127.0.0.1:8000/api/`
- Authentication: Session-based or Token-based

API endpoints are available for:
- User management
- Course management
- Quiz management
- Result management

## 🔒 Security Features

- Password hashing (Django's PBKDF2)
- CSRF protection
- XSS protection
- SQL injection prevention
- Admin-only password reset
- Role-based access control

## 📝 Configuration

### Database Configuration

Default is SQLite. To use PostgreSQL or MySQL, update `config/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Email Configuration

Update email settings in `.env` or `config/settings.py` for password reset emails and notifications.

## 🐛 Troubleshooting

### Common Issues

1. **ModuleNotFoundError**
   - Ensure virtual environment is activated
   - Run `pip install -r requirements/base.txt`

2. **Database Errors**
   - Run `python manage.py migrate`
   - Check database permissions

3. **Static Files Not Loading**
   - Run `python manage.py collectstatic`
   - Check `STATIC_ROOT` and `STATIC_URL` in settings

4. **Port Already in Use**
   - Use a different port: `python manage.py runserver 8001`

5. **Password Reset Not Working**
   - Ensure you're logged in as a superuser
   - Check email configuration if emails aren't sending

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

See `CONTRIBUTING.md` for detailed guidelines.

## 📄 License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## 👥 Authors

- **Original Project**: [adilmohak/django-lms](https://github.com/adilmohak/django-lms)
- **Forked & Enhanced**: [redefinitin/educational-platform](https://github.com/redefinitin/educational-platform)

## 🙏 Acknowledgments

- Django community
- All contributors and users
- Open source libraries used in this project

## 📞 Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check existing issues and discussions
- Review documentation in the project

---

**Made with ❤️ for education**

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from course.models import Program, Course, CourseAllocation
from course.utils import unique_slug_generator
from accounts.models import Student
from result.models import TakenCourse
from core.models import Session, Semester
from accounts.utils import generate_password
import random

User = get_user_model()

# Sample names for generating user data
FIRST_NAMES = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Jessica', 
               'William', 'Ashley', 'James', 'Amanda', 'Christopher', 'Melissa', 'Daniel', 'Nicole']
LAST_NAMES = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
              'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Wilson', 'Anderson', 'Thomas', 'Taylor']


class Command(BaseCommand):
    help = 'Adds sample data: programs, courses, lecturers, students, and course allocations'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing sample data before adding new data',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write(self.style.WARNING('Clearing existing sample data...'))
            # Clear sample data (be careful with this)
            TakenCourse.objects.all().delete()
            CourseAllocation.objects.all().delete()
            Student.objects.all().delete()
            User.objects.filter(is_lecturer=True).delete()
            User.objects.filter(is_student=True).delete()
            Course.objects.all().delete()
            Program.objects.all().delete()

        with transaction.atomic():
            # Create or get current session and semester
            session, _ = Session.objects.get_or_create(
                session="2024/2025",
                defaults={'is_current_session': True}
            )
            if not session.is_current_session:
                Session.objects.update(is_current_session=False)
                session.is_current_session = True
                session.save()

            semester, _ = Semester.objects.get_or_create(
                semester="First",
                defaults={'is_current_semester': True, 'session': session}
            )
            if not semester.is_current_semester:
                Semester.objects.update(is_current_semester=False)
                semester.is_current_semester = True
                semester.session = session
                semester.save()

            # 1. Create Programs
            self.stdout.write(self.style.SUCCESS('Creating programs...'))
            programs_data = [
                {
                    'title': 'Computer Science',
                    'summary': 'A comprehensive program covering computer science fundamentals, programming, algorithms, and software engineering.'
                },
                {
                    'title': 'Business Administration',
                    'summary': 'Learn business management, finance, marketing, and entrepreneurship skills.'
                },
                {
                    'title': 'Engineering',
                    'summary': 'Engineering principles and practices across various disciplines including civil, mechanical, and electrical engineering.'
                },
                {
                    'title': 'Mathematics',
                    'summary': 'Advanced mathematics including calculus, algebra, statistics, and mathematical modeling.'
                },
                {
                    'title': 'Psychology',
                    'summary': 'Study of human behavior, mental processes, and psychological research methods.'
                }
            ]

            programs = []
            for prog_data in programs_data:
                program, created = Program.objects.get_or_create(
                    title=prog_data['title'],
                    defaults={'summary': prog_data['summary']}
                )
                programs.append(program)
                if created:
                    self.stdout.write(f'  Created program: {program.title}')

            # 2. Create Courses
            self.stdout.write(self.style.SUCCESS('Creating courses...'))
            courses_data = [
                # Computer Science courses
                {'title': 'Introduction to Programming', 'code': 'CS101', 'credit': 3, 'level': 'Bachelor', 'year': 1, 'semester': 'First', 'program_idx': 0},
                {'title': 'Data Structures and Algorithms', 'code': 'CS201', 'credit': 4, 'level': 'Bachelor', 'year': 2, 'semester': 'First', 'program_idx': 0},
                {'title': 'Database Systems', 'code': 'CS301', 'credit': 3, 'level': 'Bachelor', 'year': 3, 'semester': 'First', 'program_idx': 0},
                {'title': 'Software Engineering', 'code': 'CS302', 'credit': 4, 'level': 'Bachelor', 'year': 3, 'semester': 'Second', 'program_idx': 0},
                # Business Administration courses
                {'title': 'Principles of Management', 'code': 'BA101', 'credit': 3, 'level': 'Bachelor', 'year': 1, 'semester': 'First', 'program_idx': 1},
                {'title': 'Financial Accounting', 'code': 'BA201', 'credit': 3, 'level': 'Bachelor', 'year': 2, 'semester': 'First', 'program_idx': 1},
                {'title': 'Marketing Management', 'code': 'BA301', 'credit': 3, 'level': 'Bachelor', 'year': 3, 'semester': 'First', 'program_idx': 1},
                {'title': 'Business Strategy', 'code': 'BA302', 'credit': 4, 'level': 'Bachelor', 'year': 3, 'semester': 'Second', 'program_idx': 1},
                # Engineering courses
                {'title': 'Engineering Mathematics', 'code': 'ENG101', 'credit': 4, 'level': 'Bachelor', 'year': 1, 'semester': 'First', 'program_idx': 2},
                {'title': 'Mechanics and Materials', 'code': 'ENG201', 'credit': 3, 'level': 'Bachelor', 'year': 2, 'semester': 'First', 'program_idx': 2},
                {'title': 'Electrical Circuits', 'code': 'ENG301', 'credit': 3, 'level': 'Bachelor', 'year': 3, 'semester': 'First', 'program_idx': 2},
                # Mathematics courses
                {'title': 'Calculus I', 'code': 'MATH101', 'credit': 4, 'level': 'Bachelor', 'year': 1, 'semester': 'First', 'program_idx': 3},
                {'title': 'Linear Algebra', 'code': 'MATH201', 'credit': 3, 'level': 'Bachelor', 'year': 2, 'semester': 'First', 'program_idx': 3},
                # Psychology courses
                {'title': 'Introduction to Psychology', 'code': 'PSY101', 'credit': 3, 'level': 'Bachelor', 'year': 1, 'semester': 'First', 'program_idx': 4},
                {'title': 'Cognitive Psychology', 'code': 'PSY201', 'credit': 3, 'level': 'Bachelor', 'year': 2, 'semester': 'First', 'program_idx': 4},
            ]

            courses = []
            for course_data in courses_data:
                program = programs[course_data['program_idx']]
                
                course, created = Course.objects.get_or_create(
                    code=course_data['code'],
                    defaults={
                        'title': course_data['title'],
                        'slug': '',  # Will be auto-generated by pre_save signal
                        'credit': course_data['credit'],
                        'summary': f"Course description for {course_data['title']}",
                        'program': program,
                        'level': course_data['level'],
                        'year': course_data['year'],
                        'semester': course_data['semester'],
                        'is_elective': False
                    }
                )
                # Generate slug if it wasn't created or is empty
                if not course.slug:
                    course.slug = unique_slug_generator(course)
                    course.save()
                courses.append(course)
                if created:
                    self.stdout.write(f'  Created course: {course.title} ({course.code})')

            # 3. Create Lecturers
            self.stdout.write(self.style.SUCCESS('Creating lecturers...'))
            lecturers = []
            lecturer_passwords = {}
            # Create 5 lecturers with IDs LEC001-LEC005
            existing_lecturer_count = User.objects.filter(is_lecturer=True).count()

            for i in range(1, 6):  # Create 5 lecturers (LEC001-LEC005)
                username = f"LEC{i:03d}"
                # Skip if already exists
                if User.objects.filter(username=username).exists():
                    lecturer = User.objects.get(username=username)
                    lecturers.append(lecturer)
                    continue
                password = generate_password()
                first_name = random.choice(FIRST_NAMES)
                last_name = random.choice(LAST_NAMES)
                email = f"{username.lower()}@university.edu"

                lecturer = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name,
                    is_lecturer=True,
                    gender=random.choice(['M', 'F']),
                    phone=f"+1-{random.randint(200,999)}-{random.randint(200,999)}-{random.randint(1000,9999)}",
                    address=f"{random.randint(100,9999)} {random.choice(['Main', 'Oak', 'Park', 'Elm'])} St, City, State {random.randint(10000,99999)}"
                )
                lecturers.append(lecturer)
                lecturer_passwords[lecturer.username] = password
                self.stdout.write(f'  Created lecturer: {lecturer.username} - Password: {password}')

            # 4. Allocate Courses to Lecturers
            self.stdout.write(self.style.SUCCESS('Allocating courses to lecturers...'))
            # Distribute courses among lecturers
            courses_per_lecturer = len(courses) // len(lecturers) if lecturers else 0
            for idx, lecturer in enumerate(lecturers):
                start_idx = idx * courses_per_lecturer
                end_idx = start_idx + courses_per_lecturer
                if idx == len(lecturers) - 1:  # Last lecturer gets remaining courses
                    end_idx = len(courses)
                
                lecturer_courses = courses[start_idx:end_idx]
                
                if lecturer_courses:
                    allocation, created = CourseAllocation.objects.get_or_create(
                        lecturer=lecturer,
                        defaults={'session': session}
                    )
                    for course in lecturer_courses:
                        allocation.courses.add(course)
                    self.stdout.write(f'  Allocated {len(lecturer_courses)} courses to {lecturer.username}')

            # 5. Create Students
            self.stdout.write(self.style.SUCCESS('Creating students...'))
            students = []
            student_passwords = {}
            # Create 10 students with IDs STU001-STU010
            existing_student_count = User.objects.filter(is_student=True).count()

            for i in range(1, 11):  # Create 10 students (STU001-STU010)
                username = f"STU{i:03d}"
                # Skip if already exists
                if User.objects.filter(username=username).exists():
                    user = User.objects.get(username=username)
                    student = Student.objects.get(student=user)
                    students.append(student)
                    continue
                password = generate_password()
                first_name = random.choice(FIRST_NAMES)
                last_name = random.choice(LAST_NAMES)
                email = f"{username.lower()}@student.university.edu"
                
                # Assign random program and level
                program = random.choice(programs)
                level = random.choice(['Bachelor', 'Master'])

                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    first_name=first_name,
                    last_name=last_name,
                    is_student=True,
                    gender=random.choice(['M', 'F']),
                    phone=f"+1-{random.randint(200,999)}-{random.randint(200,999)}-{random.randint(1000,9999)}",
                    address=f"{random.randint(100,9999)} {random.choice(['Main', 'Oak', 'Park', 'Elm'])} St, City, State {random.randint(10000,99999)}"
                )

                student = Student.objects.create(
                    student=user,
                    level=level,
                    program=program
                )
                students.append(student)
                student_passwords[user.username] = password
                self.stdout.write(f'  Created student: {user.username} - Password: {password} - Program: {program.title}')

            # 6. Enroll Students in Courses
            self.stdout.write(self.style.SUCCESS('Enrolling students in courses...'))
            for student in students:
                # Get courses from student's program and level
                student_courses = [c for c in courses if c.program == student.program and c.level == student.level]
                
                # If no courses match program/level, enroll in any courses from their program
                if not student_courses:
                    student_courses = [c for c in courses if c.program == student.program]
                
                # Enroll in courses (up to available courses, minimum 1 if available)
                if student_courses:
                    num_courses = min(random.randint(1, 5), len(student_courses))
                    enrolled_courses = random.sample(student_courses, num_courses)
                    
                    for course in enrolled_courses:
                        TakenCourse.objects.get_or_create(
                            student=student,
                            course=course
                        )
                    self.stdout.write(f'  Enrolled {student.student.username} in {len(enrolled_courses)} courses')
                else:
                    self.stdout.write(self.style.WARNING(f'  No courses available for {student.student.username} (Program: {student.program.title}, Level: {student.level})'))

        # Print summary
        self.stdout.write(self.style.SUCCESS('\n=== Sample Data Creation Complete ==='))
        self.stdout.write(f'Programs created: {len(programs)}')
        self.stdout.write(f'Courses created: {len(courses)}')
        self.stdout.write(f'Lecturers created: {len(lecturers)}')
        self.stdout.write(f'Students created: {len(students)}')
        
        self.stdout.write(self.style.WARNING('\n=== Lecturer Credentials ==='))
        for username, password in lecturer_passwords.items():
            self.stdout.write(f'{username}: {password}')
        
        self.stdout.write(self.style.WARNING('\n=== Student Credentials ==='))
        for username, password in student_passwords.items():
            self.stdout.write(f'{username}: {password}')


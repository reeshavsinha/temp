from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import Student

User = get_user_model()


class Command(BaseCommand):
    help = 'Lists all lecturer and student credentials (passwords need to be reset to view)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('\n=== LECTURER CREDENTIALS ==='))
        lecturers = User.objects.filter(is_lecturer=True).order_by('username')
        
        if not lecturers.exists():
            self.stdout.write(self.style.WARNING('No lecturers found.'))
        else:
            for lec in lecturers:
                self.stdout.write(f'Username: {lec.username}')
                self.stdout.write(f'  Name: {lec.get_full_name}')
                self.stdout.write(f'  Email: {lec.email}')
                self.stdout.write(f'  Password: [HASHED - Use reset password feature in admin panel]')
                self.stdout.write('')
        
        self.stdout.write(self.style.SUCCESS('\n=== STUDENT CREDENTIALS ==='))
        students = User.objects.filter(is_student=True).order_by('username')
        
        if not students.exists():
            self.stdout.write(self.style.WARNING('No students found.'))
        else:
            for stu in students:
                student_obj = Student.objects.filter(student=stu).first()
                program = student_obj.program.title if student_obj and student_obj.program else 'N/A'
                self.stdout.write(f'Username: {stu.username}')
                self.stdout.write(f'  Name: {stu.get_full_name}')
                self.stdout.write(f'  Email: {stu.email}')
                self.stdout.write(f'  Program: {program}')
                self.stdout.write(f'  Password: [HASHED - Use reset password feature in admin panel]')
                self.stdout.write('')
        
        self.stdout.write(self.style.WARNING('\nNOTE: Passwords are hashed in the database for security.'))
        self.stdout.write(self.style.WARNING('To view/reset passwords, use the "Reset Password" button in the admin panel when editing a user.'))


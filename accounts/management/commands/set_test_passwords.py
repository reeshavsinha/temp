from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import Student

User = get_user_model()


class Command(BaseCommand):
    help = 'Sets all lecturer and student passwords to test passwords for easy testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--lecturer-password',
            type=str,
            default='lecturer123',
            help='Password to set for all lecturers (default: lecturer123)',
        )
        parser.add_argument(
            '--student-password',
            type=str,
            default='student123',
            help='Password to set for all students (default: student123)',
        )

    def handle(self, *args, **options):
        lecturer_password = options['lecturer_password']
        student_password = options['student_password']
        
        self.stdout.write(self.style.SUCCESS('\n=== Setting Lecturer Passwords ==='))
        lecturers = User.objects.filter(is_lecturer=True).order_by('username')
        
        if not lecturers.exists():
            self.stdout.write(self.style.WARNING('No lecturers found.'))
        else:
            for lec in lecturers:
                lec.set_password(lecturer_password)
                lec.save()
                self.stdout.write(f'✓ Set password for {lec.username} ({lec.get_full_name})')
        
        self.stdout.write(self.style.SUCCESS('\n=== Setting Student Passwords ==='))
        students = User.objects.filter(is_student=True).order_by('username')
        
        if not students.exists():
            self.stdout.write(self.style.WARNING('No students found.'))
        else:
            for stu in students:
                stu.set_password(student_password)
                stu.save()
                self.stdout.write(f'✓ Set password for {stu.username} ({stu.get_full_name})')
        
        self.stdout.write(self.style.SUCCESS('\n=== TEST CREDENTIALS SUMMARY ==='))
        self.stdout.write(self.style.WARNING(f'\nAll Lecturers:'))
        self.stdout.write(f'  Password: {lecturer_password}')
        for lec in lecturers:
            self.stdout.write(f'  - {lec.username} ({lec.get_full_name})')
        
        self.stdout.write(self.style.WARNING(f'\nAll Students:'))
        self.stdout.write(f'  Password: {student_password}')
        for stu in students:
            self.stdout.write(f'  - {stu.username} ({stu.get_full_name})')


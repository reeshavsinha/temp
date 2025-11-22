# Django LMS Database Structure

This document provides a comprehensive overview of the database structure for the Django Learning Management System.

## Overview

The LMS uses Django's ORM with SQLite as the default database. The system supports multiple user roles: Students, Lecturers, Parents, Department Heads, and Administrators.

---

## Core Models

### 1. User Management (`accounts` app)

#### **User** (extends `AbstractUser`)
The main user model that all other user types extend.

**Fields:**
- `username` - Unique username (inherited from AbstractUser)
- `email` - Email address
- `first_name`, `last_name` - User's name
- `is_student` - Boolean flag for student role
- `is_lecturer` - Boolean flag for lecturer role
- `is_parent` - Boolean flag for parent role
- `is_dep_head` - Boolean flag for department head role
- `is_superuser` - Boolean flag for admin role (inherited)
- `is_staff` - Boolean flag for staff/admin access (inherited)
- `gender` - CharField (M/F)
- `phone` - Phone number
- `address` - Physical address
- `picture` - Profile picture (ImageField)
- `date_joined` - Account creation date (inherited)

**Relationships:**
- One-to-One with `Student`
- One-to-One with `Parent`
- One-to-One with `DepartmentHead`
- ForeignKey in `CourseAllocation` (as lecturer)
- ForeignKey in `Invoice` (payments)

#### **Student**
Extended profile for students.

**Fields:**
- `student` - OneToOneField to User
- `level` - Degree level (Bachelor/Master)
- `program` - ForeignKey to Program

**Relationships:**
- OneToOne with User
- ForeignKey to Program
- OneToOne with Parent (optional)
- ForeignKey in TakenCourse
- ForeignKey in Result

#### **Parent**
Represents a parent/guardian connected to a student.

**Fields:**
- `user` - OneToOneField to User
- `student` - OneToOneField to Student (optional)
- `first_name`, `last_name` - Parent's name
- `phone` - Contact phone
- `email` - Contact email
- `relation_ship` - Relationship to student (Father, Mother, Brother, Sister, etc.)

**Relationships:**
- OneToOne with User
- OneToOne with Student

#### **DepartmentHead**
Department head/administrator for academic programs.

**Fields:**
- `user` - OneToOneField to User
- `department` - ForeignKey to Program

**Relationships:**
- OneToOne with User
- ForeignKey to Program
- ForeignKey in CourseOffer

---

### 2. Course Management (`course` app)

#### **Program**
Academic program/department (e.g., Computer Science, Mathematics).

**Fields:**
- `title` - Program name (unique)
- `summary` - Program description

**Relationships:**
- ForeignKey in Course
- ForeignKey in Student
- ForeignKey in DepartmentHead

#### **Course**
Individual course within a program.

**Fields:**
- `slug` - URL-friendly identifier (unique)
- `title` - Course name
- `code` - Course code (unique, e.g., "CS101")
- `credit` - Credit hours
- `summary` - Course description
- `program` - ForeignKey to Program
- `level` - Degree level (Bachelor/Master)
- `year` - Year of study (1-6)
- `semester` - Semester (First/Second/Third)
- `is_elective` - Boolean for elective courses

**Relationships:**
- ForeignKey to Program
- ManyToMany in CourseAllocation
- ForeignKey in Upload
- ForeignKey in UploadVideo
- ForeignKey in Quiz
- ForeignKey in TakenCourse

#### **CourseAllocation**
Assigns lecturers to courses.

**Fields:**
- `lecturer` - ForeignKey to User
- `courses` - ManyToManyField to Course
- `session` - ForeignKey to Session

**Relationships:**
- ForeignKey to User (lecturer)
- ManyToMany to Course
- ForeignKey to Session

#### **Upload**
File uploads for courses (PDFs, documents, presentations, etc.).

**Fields:**
- `title` - File title
- `course` - ForeignKey to Course
- `file` - FileField (validates: pdf, docx, doc, xls, xlsx, ppt, pptx, zip, rar, 7zip)
- `upload_time` - Upload timestamp
- `updated_date` - Last update timestamp

**Relationships:**
- ForeignKey to Course

#### **UploadVideo**
Video uploads for courses.

**Fields:**
- `title` - Video title
- `slug` - URL-friendly identifier (unique)
- `course` - ForeignKey to Course
- `video` - FileField (validates: mp4, mkv, wmv, 3gp, f4v, avi, mp3)
- `summary` - Video description
- `timestamp` - Upload timestamp

**Relationships:**
- ForeignKey to Course

#### **CourseOffer**
Semester course offerings managed by department heads.

**Fields:**
- `dep_head` - ForeignKey to DepartmentHead

**Relationships:**
- ForeignKey to DepartmentHead

---

### 3. Quiz System (`quiz` app)

#### **Quiz**
Quiz/exam definition.

**Fields:**
- `course` - ForeignKey to Course
- `title` - Quiz title
- `slug` - URL-friendly identifier (unique)
- `description` - Quiz description
- `category` - Type (Assignment/Exam/Practice Quiz)
- `random_order` - Boolean to randomize questions
- `answers_at_end` - Boolean to show answers at end
- `exam_paper` - Boolean to store results
- `single_attempt` - Boolean to allow only one attempt
- `pass_mark` - Integer (0-100) for passing grade
- `draft` - Boolean for draft status
- `timestamp` - Creation timestamp

**Relationships:**
- ForeignKey to Course
- ManyToMany to Question
- ForeignKey in Sitting

#### **Question** (Abstract Base Class)
Base question model using table inheritance.

**Fields:**
- `quiz` - ManyToManyField to Quiz
- `figure` - Optional image (ImageField)
- `content` - Question text
- `explanation` - Answer explanation

**Subclasses:**
- `MCQuestion` - Multiple choice questions
- `EssayQuestion` - Essay questions

**Relationships:**
- ManyToMany to Quiz
- ForeignKey in Choice (via MCQuestion)

#### **MCQuestion** (extends Question)
Multiple choice question.

**Fields:**
- Inherits all Question fields
- `choice_order` - Display order (Content/Random/None)

**Relationships:**
- ForeignKey in Choice

#### **EssayQuestion** (extends Question)
Essay-style question.

**Fields:**
- Inherits all Question fields

#### **Choice**
Answer choices for multiple choice questions.

**Fields:**
- `question` - ForeignKey to MCQuestion
- `choice` - Choice text
- `correct` - Boolean for correct answer

**Relationships:**
- ForeignKey to MCQuestion

#### **Progress**
Tracks user's quiz progress across all quizzes.

**Fields:**
- `user` - OneToOneField to User
- `score` - Comma-separated score string

**Relationships:**
- OneToOne with User

#### **Sitting**
Individual quiz attempt/session.

**Fields:**
- `user` - ForeignKey to User
- `quiz` - ForeignKey to Quiz
- `course` - ForeignKey to Course
- `question_order` - Comma-separated question IDs
- `question_list` - Remaining questions
- `incorrect_questions` - Comma-separated incorrect question IDs
- `current_score` - Integer score
- `complete` - Boolean for completion status
- `user_answers` - JSON string of user answers
- `start` - Start timestamp
- `end` - End timestamp (nullable)

**Relationships:**
- ForeignKey to User
- ForeignKey to Quiz
- ForeignKey to Course

---

### 4. Results & Grading (`result` app)

#### **TakenCourse**
Student's enrollment and grades for a course.

**Fields:**
- `student` - ForeignKey to Student
- `course` - ForeignKey to Course
- `assignment` - Decimal score
- `mid_exam` - Decimal score
- `quiz` - Decimal score
- `attendance` - Decimal score
- `final_exam` - Decimal score
- `total` - Calculated total score
- `grade` - Letter grade (A+, A, A-, B+, B, B-, C+, C, C-, D, F, NG)
- `point` - Grade point
- `comment` - PASS/FAIL

**Relationships:**
- ForeignKey to Student
- ForeignKey to Course

#### **Result**
Semester/level result summary for a student.

**Fields:**
- `student` - ForeignKey to Student
- `gpa` - Grade Point Average (Float)
- `cgpa` - Cumulative GPA (Float)
- `semester` - Semester (First/Second/Third)
- `session` - Academic session (String)
- `level` - Degree level (Bachelor/Master)

**Relationships:**
- ForeignKey to Student

---

### 5. Core System (`core` app)

#### **NewsAndEvents**
News and event announcements.

**Fields:**
- `title` - Title
- `summary` - Description
- `posted_as` - Type (News/Event)
- `upload_time` - Creation timestamp
- `updated_date` - Last update timestamp

#### **Session**
Academic session (e.g., "2023/2024").

**Fields:**
- `session` - Session name (unique)
- `is_current_session` - Boolean flag
- `next_session_begins` - Date

**Relationships:**
- ForeignKey in Semester
- ForeignKey in CourseAllocation

#### **Semester**
Academic semester within a session.

**Fields:**
- `semester` - Semester name (First/Second/Third)
- `is_current_semester` - Boolean flag
- `session` - ForeignKey to Session
- `next_semester_begins` - Date

**Relationships:**
- ForeignKey to Session

#### **ActivityLog**
System activity logging.

**Fields:**
- `message` - Log message
- `created_at` - Timestamp

---

### 6. Payments (`payments` app)

#### **Invoice**
Payment invoices for users.

**Fields:**
- `user` - ForeignKey to User
- `total` - Total amount (Float)
- `amount` - Amount paid (Float)
- `payment_complete` - Boolean flag
- `invoice_code` - Invoice identifier

**Relationships:**
- ForeignKey to User

---

## Database Relationships Summary

### User Hierarchy
```
User (AbstractUser)
├── Student (OneToOne)
│   └── Parent (OneToOne, optional)
├── DepartmentHead (OneToOne)
└── [Various ForeignKeys in other models]
```

### Course Structure
```
Program
└── Course
    ├── CourseAllocation (ManyToMany via lecturer)
    ├── Upload
    ├── UploadVideo
    ├── Quiz
    └── TakenCourse (via Student)
```

### Quiz Flow
```
Quiz
├── Question (ManyToMany)
│   ├── MCQuestion (with Choices)
│   └── EssayQuestion
└── Sitting (user attempts)
```

### Academic Records
```
Student
├── TakenCourse → Course
└── Result (GPA/CGPA summary)
```

---

## Key Design Patterns

1. **Role-Based Access**: User roles determined by boolean flags (is_student, is_lecturer, etc.)
2. **Table Inheritance**: Question model uses Django's table inheritance for MCQuestion and EssayQuestion
3. **Activity Logging**: Signal-based logging for Course, Program, and Upload changes
4. **File Management**: Separate models for document uploads (Upload) and video uploads (UploadVideo)
5. **Grading System**: Comprehensive grading with assignment, mid-exam, quiz, attendance, and final exam components

---

## Database Tables

The system creates the following main tables:
- `accounts_user` - Main user table
- `accounts_student` - Student profiles
- `accounts_parent` - Parent profiles
- `accounts_departmenthead` - Department head profiles
- `course_program` - Academic programs
- `course_course` - Courses
- `course_courseallocation` - Lecturer-course assignments
- `course_upload` - Course file uploads
- `course_uploadvideo` - Course video uploads
- `course_courseoffer` - Semester course offerings
- `quiz_quiz` - Quizzes
- `quiz_question` - Base question table
- `quiz_mcquestion` - Multiple choice questions
- `quiz_essayquestion` - Essay questions
- `quiz_choice` - Multiple choice options
- `quiz_progress` - User quiz progress
- `quiz_sitting` - Quiz attempts
- `result_takencourse` - Student course enrollments and grades
- `result_result` - Semester/level results
- `core_newsandevents` - News and events
- `core_session` - Academic sessions
- `core_semester` - Semesters
- `core_activitylog` - System activity logs
- `payments_invoice` - Payment invoices

Plus Django's built-in tables (auth, admin, sessions, etc.)

---

## Notes

- The database uses SQLite by default (can be changed to PostgreSQL, MySQL, etc.)
- All models support internationalization (i18n) via django-modeltranslation
- File uploads are stored in `media/` directory
- Static files are collected in `staticfiles/` directory
- The system uses WhiteNoise for static file serving in production


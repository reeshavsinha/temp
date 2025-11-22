# Test Credentials for Django LMS

## Admin Account
- **Username:** `testadmin`
- **Password:** (Your existing password)
- **Status:** Superuser with full admin privileges

## Lecturer Accounts
All lecturers use the same password for easy testing:
- **Password:** `lecturer123`

### Lecturer List:
1. **lec-2025-1** - William Anderson (lec001@university.edu)
2. **lec-2025-2** - James Jones (lec002@university.edu)
3. **lec-2025-3** - Jane Davis (lec003@university.edu)
4. **lec-2025-4** - Christopher Smith (lec004@university.edu)
5. **lec-2025-5** - Christopher Smith (lec005@university.edu)

## Student Accounts
All students use the same password for easy testing:
- **Password:** `student123`

### Student List:
1. **ugr-2025-1** - Reeshav Sinha (reeshavs@gmail.com)
2. **ugr-2025-2** - Sarah Smith (stu001@student.university.edu) - Computer Science
3. **ugr-2025-3** - Nicole Rodriguez (stu002@student.university.edu) - Engineering
4. **ugr-2025-4** - Robert Rodriguez (stu003@student.university.edu) - Psychology
5. **ugr-2025-5** - Ashley Miller (stu004@student.university.edu) - Business Administration
6. **ugr-2025-6** - Melissa Smith (stu005@student.university.edu) - Computer Science
7. **ugr-2025-7** - Sarah Rodriguez (stu006@student.university.edu) - Engineering
8. **ugr-2025-8** - Michael Anderson (stu007@student.university.edu) - Computer Science
9. **ugr-2025-9** - John Jones (stu008@student.university.edu) - Engineering
10. **ugr-2025-10** - Amanda Hernandez (stu009@student.university.edu) - Mathematics
11. **ugr-2025-11** - Robert Davis (stu010@student.university.edu) - Computer Science

## Admin Privileges (testadmin)

As a superuser, testadmin has the following privileges:

1. **Password Reset:** Can reset passwords for any student or lecturer
   - Go to: Lecturers list → Click Edit on any lecturer → Click "Reset Password" button
   - Go to: Students list → Click Edit on any student → Click "Reset Password" button
   - The new password will be displayed in a success message

2. **User Management:**
   - Add/Edit/Delete Lecturers
   - Add/Edit/Delete Students
   - View all user profiles

3. **Course Management:**
   - Manage Programs and Courses
   - Allocate courses to lecturers
   - View all course enrollments

## How to Reset Passwords

1. Login as `testadmin`
2. Navigate to **Lecturers** or **Students** from the sidebar
3. Click **Edit** on any user
4. Click the **Reset Password** button (yellow button with key icon)
5. Confirm the action
6. The new password will be displayed in a success message

## Notes

- All passwords have been set to simple test passwords for easy testing
- To change passwords, use the `set_test_passwords` management command:
  ```bash
  python manage.py set_test_passwords --lecturer-password NEW_PASS --student-password NEW_PASS
  ```
- Passwords are hashed in the database for security
- The "Reset Password" button is only visible to superusers (admins)


# accounts/models.py

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
# CustomUser = get_user_model()

# python manage.py shell

# # from accounts.models import CustomUser
# from django.db import CustomUser
# user = CustomUser.objects.create_user(email='student1@example.com', password='test123', is_student=True)

# Now this should auto-create a StudentProfile linked to that user.

# class CustomUser(AbstractUser):
    # is_student = models.BooleanField(default=False)
    # is_faculty = models.BooleanField(default=False)

# class CustomUserManager(BaseUserManager):
#     def create_user(self, username, password=None, **extra_fields):
#         if not username:
#             # raise ValueError("The Username must be set")
#             raise ValueError("A username must be provided")
#         username = self.model.normalize_username(username)
    #     user = self.model(username=username, **extra_fields)
    #     if password:
    #         user.set_password(password)
    #     else:
    #          user.set_unusable_password()
    #     user.save()
    #     return user

    # def create_superuser(self, username, password=None, **extra_fields):
    #     extra_fields.setdefault("is_staff", True)
    #     extra_fields.setdefault("is_superuser", True)
    #     if extra_fields.get("is_staff") is not True:
    #         raise ValueError("Superuser must have is_staff=True.")
    #     if extra_fields.get("is_superuser") is not True:
    #         raise ValueError("Superuser must have is_superuser=True.")

    #     return self.create_user(username=username, password=password, **extra_fields)
    #     # return self.create_user(username, password, **extra_fields)

class CustomUserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError("The Username must be set")
        username = self.model.normalize_username(username)
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(username, password, **extra_fields)
    
# USER_TYPE_CHOICES = (
#     ('student', 'Student'),
#     ('faculty', 'Faculty'),
# )
# class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ("student", "Student"),
        ("faculty", "Faculty"),
        ("admin", "Admin"),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default="student")

    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.name
USER_TYPE_CHOICES = (
        ('student', 'Student'),
        ('faculty', 'Faculty'),
)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=150, unique=True)
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='student')
    is_student = models.BooleanField(default=False)
    is_faculty = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    # department = models.ForeignKey(
    #     "students.Department",
    #     on_delete=models.SET_NULL,
    #     null=True, blank=True,
    #     related_name="users"
    # )

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.username

# class CustomUser(AbstractUser):
#     USER_TYPE_CHOICES = (
#         ('student', 'Student'),
#         ('faculty', 'Faculty'),
#     )
#     user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='student')
# # accounts/models.py (continued)

# students/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

# class CustomUser(AbstractUser):
#     USER_TYPE_CHOICES = (
#         ("student", "Student"),
#         ("faculty", "Faculty"),
#         ("admin", "Admin"),
#     )
#     user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default="student")

#     def __str__(self):
#         return self.username

# class StudentProfile(models.Model):
#     # user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
#     # roll_number = models.CharField(max_length=10)
#     # course = models.CharField(max_length=100)
#     # student_number = models.PositiveIntegerField()
#     # first_name = models.CharField(max_length=50)
#     # last_name = models.CharField(max_length=50)
#     # email = models.EmailField(max_length=100)
#     # field_of_study = models.CharField(max_length=50)
#     # gpa = models.FloatField()
#     user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
#     student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="profile")
#     roll_number = models.CharField(max_length=10, unique=True)
#     course = models.CharField(max_length=100)

    # def __str__(self):
    #     return f"Student: {self.first_name} {self.last_name}"
    # def __str__(self):
    #     return f"Student: {self.user.email}"

    
class FacultyProfile(models.Model):
    first_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50,  blank=True, null=True)
    email = models.EmailField(max_length=100,  blank=True, null=True)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="faculty_profile")
    # faculty_id = models.CharField(max_length=20,blank=True, null=True)
    employee_id = models.CharField(max_length=10,blank=True, null=True)
    # department = models.CharField(max_length=100, blank=True, null=True)
    # department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="faculty_members")
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    designation = models.CharField(max_length=50, blank=True, null=True)
    degree = models.CharField(max_length=100, blank=True)
    rank = models.CharField(max_length=20, blank=True)
    subjects = models.TextField(help_text="Comma-separated list of subjects", blank=True)
    photo = models.ImageField(upload_to="faculty_photos/", blank=True, null=True)
    specialization = models.CharField(max_length=200, blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    # address = models.TextField(blank=True)
    # def __str__(self):
    #     return f"Faculty: {self.user.username}"
    def __str__(self):
        return f"{self.user.username}"

class Faculty(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    # department = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.user.get_full_name()


# class Student(models.Model):
#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
#     roll_no = models.CharField(max_length=50, unique=True)
#     faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)

#     def __str__(self):
#         return f"{self.roll_no} - {self.user.get_full_name()}"



from django.contrib.auth.models import User
from django.conf import settings

class Course(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="courses", null=True, blank=True)
    # description = models.TextField(blank=True)
    # faculty = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True, blank=True, limit_choices_to={'user_type': 'faculty'})
    # faculty = models.ForeignKey(User, on_delete=models.CASCADE, related_name="courses_taught")  
    # students = models.ManyToManyField(CustomUser, related_name="courses_enrolled", blank=True, null=True)
    course_code = models.CharField(max_length=20, unique=True, null=True, blank=True)
    course_name = models.CharField(max_length=255, null=True)
    faculty = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="courses",
        null=True, blank=True
    )

    def __str__(self):
        return f"{self.course_code} - {self.course_name}"
  
    def __str__(self):
        return self.course_name

    def __str__(self):
        return self.name
    
class StudentDepartment(models.Model):
    student = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_department")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="students")

    def __str__(self):
        return f"{self.student.username} → {self.department.name}"
    
from django.conf import settings
class Subject(models.Model):
    SUBJECT_TYPES = [
        ("core", "Core"),
        ("elective", "Elective"),
    ]

    name = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="subjects")
    faculty = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={"user_type": "faculty"})
    code = models.CharField(max_length=20, unique=True)
    subject_type = models.CharField(max_length=10, choices=SUBJECT_TYPES, default="core")
    is_elective = models.BooleanField(default=False)
    subject_code = models.CharField(max_length=20, unique=True)
    subject_name = models.CharField(max_length=255)
    enrolled_subjects = models.ManyToManyField("Subject", related_name="enrolled_students", blank=True)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="student_profile", null=True, blank=True)
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subjects",null=True, blank=True)
    # subject_type = models.CharField(max_length=10, choices=SUBJECT_TYPES, default="core")

    def __str__(self):
        return f"{self.subject_name} ({self.course.course_name})"
    def __str__(self):
        return f"{self.name} ({self.subject_type})"
    def __str__(self):
        return f"{self.name} ({self.code})"
    def __str__(self):
        return f"{self.name} ({'Elective' if self.is_elective else 'Core'})"
    # def __str__(self):
    #     return f"{self.name} - {self.course.name}"
    # def __str__(self):
    #     return f"{self.name} ({self.get_subject_type_display()})"

class StudentCourseEnrollment(models.Model):
     student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={"user_type": "student"})
     course = models.ForeignKey(Course, on_delete=models.CASCADE)
     subjects = models.ManyToManyField(Subject, blank=True)
#     # enrolled_on = models.DateTimeField(auto_now_add=True)

# class Enrollment(models.Model):
#     student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments")
#     course = models.ForeignKey("Course", on_delete=models.CASCADE, related_name="enrollments")
#     enrolled_at = models.DateTimeField(auto_now_add=True)

class Meta:
        unique_together = ("student", "course")  # prevent duplicate enrollments

def __str__(self):
        return f"{self.student.username} → {self.course.course_name}"

class StudentSubjectEnrollment(models.Model):
    """ Handles elective subject choices """
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'user_type': 'student'}
    )
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    enrolled_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'subject')
    
#Create your models here.
class Student(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_number = models.PositiveIntegerField(null=True, blank=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    field_of_study = models.CharField(max_length=50)
    gpa = models.FloatField(null=True, blank=True)
    photo = models.ImageField(upload_to='student_photos/', null=True, blank=True)
    courses = models.ManyToManyField(Course, blank=True, related_name="students")
    performance = models.CharField(
        max_length=100, 
        null=True, 
        blank=True,
        help_text="Enter performance remarks (e.g., Excellent, Average, 85%)"
    )
    # subjects = models.ManyToManyField(Subject, blank=True, related_name="students")
    # courses = models.ManyToManyField(Course, blank=True, related_name="students")

# def __str__(self):
#     return f'Student: {self.first_name} {self.last_name}'
def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_number})"
def __str__(self):
        return self.user.get_full_name()

class StudentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    department = models.CharField(max_length=50,blank=True, null=True)
    batch = models.CharField(max_length=20, blank=True, null=True)
    rank = models.CharField(max_length=20, blank=True, null=True)
    photo = models.ImageField(upload_to="student_photos/", blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)
    first_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50,  blank=True, null=True)
    email = models.EmailField(max_length=100,  blank=True, null=True)

    # roll_number = models.CharField(max_length=10)
    # course = models.CharField(max_length=100)
    # student_number = models.PositiveIntegerField()
    # first_name = models.CharField(max_length=50)
    # last_name = models.CharField(max_length=50)
    # email = models.EmailField(max_length=100)
    # field_of_study = models.CharField(max_length=50)
    # gpa = models.FloatField()
    # user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="profile", blank=True, null=True)
    # roll_number = models.CharField(max_length=10, unique=True,blank=True, null=True)
    course = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.student.first_name} ({self.roll_number})"
    def __str__(self):
        return f"{self.user.username} - {self.course}"

#from django.db import models
import uuid

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13, unique=True)
    publisher = models.CharField(max_length=255)
    published_date = models.DateField()
    category = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    available = models.PositiveIntegerField()
    language = models.CharField(max_length=100)
    added_on = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.title} by {self.author}"
    
# models.py

@property
def profile(self):
    if self.is_student:
        return self.studentprofile
    elif self.is_faculty:
        return self.facultyprofile
    return None

class Announcement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    # created_by = models.ForeignKey(
    #     CustomUser,
    #     on_delete=models.CASCADE,
    #     limit_choices_to={'user_type': 'faculty'}
    # )
    # created_on = models.DateTimeField(auto_now_add=True)
    message = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    posted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="announcements"
    )  # faculty
    grace_marks = models.PositiveIntegerField(default=0, help_text="Leave 0 if not applicable")

    def __str__(self):
        return f"{self.title} - {self.date_posted.strftime('%Y-%m-%d')}"
    
# class StudentAnnouncement(models.Model):
#      title = models.CharField(max_length=200)
#      message = models.TextField()
#      created_at = models.DateTimeField(auto_now_add=True)
#      created_by = models.ForeignKey(User, on_delete=models.CASCADE)

#      def __str__(self):
#         return self.title

#      def __str__(self):
#          return self.title

class AcademicPerformance(models.Model):
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="performance", limit_choices_to={'user_type': 'student'})
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.CharField(max_length=5)   # e.g., A, B+, C, etc.
    remarks = models.TextField(blank=True, null=True)
    recorded_on = models.DateTimeField(auto_now_add=True)
    recorded_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="performance_recorded")
    academic_marks = models.FloatField(default=0)  # overall or average academic score
    extracurricular_marks = models.FloatField(default=0)
    cocurricular_marks = models.FloatField(default=0)
    grace_marks = models.FloatField(default=0)

    updated_at = models.DateTimeField(auto_now=True)

    @property
    def total_score(self):
        return (
            self.academic_marks
            + self.extracurricular_marks
            + self.cocurricular_marks
            + self.grace_marks
        )

    def __str__(self):
        return f"Performance of {self.student.user.username}"
    
    def __str__(self):
        return f"{self.student.username} - {self.subject.name} ({self.grade})"
    
class Attendance(models.Model):
    # student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'user_type': 'student'})
    # subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    student = models.ForeignKey("students.Student", on_delete=models.CASCADE, null=True, blank=True)  # ✅ FK
    subject = models.ForeignKey("students.Subject", on_delete=models.CASCADE, null=True, blank=True)
    student_name = models.CharField(max_length=100, null=True, blank=True)
    date = models.DateField(default=timezone.now, editable=True)
    student_username = models.CharField(max_length=100, null=True, blank=True)
    # faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, null=True)
    # date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=[("Present", "Present"), ("Absent", "Absent"), ("Medical", "Medical")])
    # marked_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="attendance_marked", null=True, blank=True)

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"

    class Meta:
        unique_together = ('student', 'subject', 'date')

# class FacultyAttendance(models.Model):
#     faculty = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'is_staff': True})
#     date = models.DateField(auto_now_add=True)
#     status = models.CharField(max_length=10, choices=[('Present', 'Present'), ('Absent', 'Absent')])

#     def __str__(self):
#         return f"{self.faculty.username} - {self.date} - {self.status}"



class MedicalReport(models.Model):
    # student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'user_type': 'student'})
    # student = models.ForeignKey(
    #     User, on_delete=models.CASCADE, related_name='medical_reports'
    # )
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='medical_reports')
    title = models.CharField(max_length=255, null=True, blank=True)
    file = models.FileField(upload_to="medical_reports/")
    uploaded_on = models.DateTimeField(auto_now_add=True)

    # def __str__(self):
    #     return f"{self.student.username} - Report {self.id}"
    def __str__(self):
        return f"{self.title} - {self.student.username}"

# class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('faculty', 'Faculty'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')

    # courses_enrolled = models.ManyToManyField(
    #     "faculty.Course", 
    #     related_name="enrolled_students", 
    #     blank=True
    # )

class Grade(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="grades"
    )
    course = models.ForeignKey(
        'Course',
        on_delete=models.CASCADE,
        related_name="grades"
    )
    grade = models.CharField(max_length=5)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    exam_name = models.CharField(max_length=100, null=True, blank=True)
    date = models.DateField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"{self.student.username} - {self.course.course_name}: {self.grade}"

    def __str__(self):
        return f"{self.student.name} - {self.subject.name} ({self.exam_name})"

class AttendanceTracker(models.Model):
    STATUS_CHOICES = [
        ("Present", "Present"),
        ("Absent", "Absent"),
        ("Leave", "Leave"),
    ]

    student = models.ForeignKey("Student", on_delete=models.CASCADE, related_name="attendance_records")
    subject = models.ForeignKey("Subject", on_delete=models.CASCADE, related_name="attendance_records")
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Absent")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "subject", "date")  # prevent duplicate entries
        ordering = ["-date"]

    def __str__(self):
        return f"{self.student.user.username} - {self.subject.course.course_name} - {self.date} - {self.status}"

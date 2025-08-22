# accounts/models.py

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
# CustomUser = get_user_model()

# python manage.py shell

# # from accounts.models import CustomUser
# from django.db import CustomUser
# user = CustomUser.objects.create_user(email='student1@example.com', password='test123', is_student=True)

# Now this should auto-create a StudentProfile linked to that user.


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


class CustomUser(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=150, unique=True)
    is_student = models.BooleanField(default=False)
    is_faculty = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.username
    
class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('student', 'Student'),
        ('faculty', 'Faculty'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='student')
# accounts/models.py (continued)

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
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    #faculty_id = models.CharField(max_length=20)
    employee_id = models.CharField(max_length=10)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=50)

    # def __str__(self):
    #     return f"Faculty: {self.user.username}"
    def __str__(self):
        return f"{self.user.username} ({self.department})"




class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)


#Create your models here.
class Student(models.Model):
    student_number = models.PositiveIntegerField()
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    field_of_study = models.CharField(max_length=50)
    gpa = models.FloatField()

# def __str__(self):
#     return f'Student: {self.first_name} {self.last_name}'
def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_number})"

class StudentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    # roll_number = models.CharField(max_length=10)
    # course = models.CharField(max_length=100)
    # student_number = models.PositiveIntegerField()
    # first_name = models.CharField(max_length=50)
    # last_name = models.CharField(max_length=50)
    # email = models.EmailField(max_length=100)
    # field_of_study = models.CharField(max_length=50)
    # gpa = models.FloatField()
    # user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="profile")
    roll_number = models.CharField(max_length=10, unique=True)
    course = models.CharField(max_length=100)

    def __str__(self):
        return f"Profile of {self.student.first_name} ({self.roll_number})"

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

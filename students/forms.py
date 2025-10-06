from django import forms
from .models import Student
# from .models import Student, StudentProfile, FacultyProfile
from .models import StudentProfile, FacultyProfile
from .models import CustomUser

class StudentForm(forms.ModelForm):
  send_email = forms.BooleanField(required=False, initial=True, help_text="Send login details to student")
  class Meta:
    model = Student
    fields = ['student_number', 'first_name', 'last_name', 'email', 'field_of_study', 'gpa']
    labels = {
      'student_number': 'Student Number',
      'first_name': 'First Name',
      'last_name': 'Last Name',
      'email': 'Email',
      'field_of_study': 'Field of Study',
      'gpa': 'GPA'
    }
    widgets = {
      'student_number': forms.NumberInput(attrs={'class': 'form-control'}),
      'first_name': forms.TextInput(attrs={'class': 'form-control'}),
      'last_name': forms.TextInput(attrs={'class': 'form-control'}),
      'email': forms.EmailInput(attrs={'class': 'form-control'}),
      'field_of_study': forms.TextInput(attrs={'class': 'form-control'}),
      'gpa': forms.NumberInput(attrs={'class': 'form-control'}),
    }

# # from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Student, StudentProfile
from .models import FacultyProfile   # assuming you keep FacultyProfile in a separate app/models

CustomUser = get_user_model()

# # ---------------------------
# # Base User Registration Form
# # ---------------------------
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

class Meta:
    model = CustomUser
    fields = ["username", "email", "password1", "password2"]


# # ---------------------------
# # Student Registration Form
# # ---------------------------
class StudentRegistrationForm(UserRegisterForm):
    class Meta(UserRegisterForm.Meta):
        model = CustomUser
        #  fields = UserRegisterForm.Meta.fields  # username, email, password1, password2
        fields = ["username", "email", "password1", "password2"]

    # roll_number = forms.CharField(max_length=10, required=True)
    # course = forms.CharField(max_length=100, required=True)
    # student_number = forms.IntegerField(required=True)
    # field_of_study = forms.CharField(max_length=50, required=True)
    # gpa = forms.FloatField(required=False)


# def save(self, commit=True):
#     user = super().save(commit=False)
#     user.is_student = True   # assuming your CustomUser has this flag
#     if commit:
#         user.save()
#              # create student & student profile
#         student = Student.objects.create(
#         user=user,
#         roll_no=self.cleaned_data["roll_no"],
#         course=self.cleaned_data["course"],
#         year=self.cleaned_data["year"]
#         )
#     return user


        #          student_number=self.cleaned_data["student_number"],
        #          first_name=user.username,  # you can extend to take from form
        #          last_name="",
        #          email=self.cleaned_data["email"],
        #          field_of_study=self.cleaned_data["field_of_study"],
        #          gpa=self.cleaned_data.get("gpa", 0.0),
        #      )
        #      StudentProfile.objects.create(
        #          user=user,
        #          student=student,
        #          roll_number=self.cleaned_data["roll_number"],
        #          course=self.cleaned_data["course"],
        #      )


# # ---------------------------
# # Faculty Registration Form
# # ---------------------------
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class FacultyRegistrationForm(UserRegisterForm):
    # password = forms.CharField(widget=forms.PasswordInput, min_length=8)
    # confirm_password = forms.CharField(widget=forms.PasswordInput)
    #  faculty_id = forms.CharField(max_length=20, required=True)
    #  department = forms.CharField(max_length=100, required=True)
    #  designation = forms.CharField(max_length=50, required=True)

    class Meta(UserRegisterForm.Meta):
            model = CustomUser
            # fields = ["username", "email", "password"]
        #  fields = UserRegisterForm.Meta.fields
            fields = ["username", "email", "password1", "password2"]

    #  def save(self, commit=True):
    #      user = super().save(commit=False)
    #      user.is_faculty = True   # assuming CustomUser has this flag
    #      if commit:
    #         User.save()
    #         FacultyProfile.objects.create(user=user)  # link profile
    #     return user
def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        user.is_faculty = True   # mark as faculty
        if commit:
            user.save()
            FacultyProfile.objects.create(user=user)  # link profile
        return user
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match")
        return cleaned_data
        #      # create faculty profile
        #      FacultyProfile.objects.create(
        #         user=user,
        #         faculty_id=self.cleaned_data["faculty_id"],
        #         department=self.cleaned_data["department"],
        #         designation=self.cleaned_data["designation"],
        #      )
        #  return user

class StudentLoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)


from .models import Announcement

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ["title", "description", "message", "grace_marks"]

class StudentProfileForm(forms.ModelForm):
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = StudentProfile
        fields = ['first_name', 'last_name', 'email' , 'batch', 'course', 'rank', 'photo', 'date_of_birth', 'address', 'department']

        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    def save(self, commit=True, user=None):
        profile = super().save(commit=False)
        if user:
        # Pre-fill user details
            self.fields['first_name'].initial = user.first_name
            self.fields['last_name'].initial = user.last_name
            self.fields['email'].initial = user.email
        if user:
            user.first_name = self.cleaned_data['first_name']
            user.last_name = self.cleaned_data['last_name']
            user.email = self.cleaned_data['email']
            if commit:
                user.save()
                profile.user = user
                profile.save()
        return profile

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)  # store user for name/email sync
        super(StudentProfileForm, self).__init__(*args, **kwargs)

    # Apply Bootstrap classes
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control mb-2'})

    # Pre-fill from user object if available
        if self.user:
            self.fields['name'].initial = f"{self.user.first_name} {self.user.last_name}"
            self.fields['email'].initial = self.user.email

    # ✅ Validations
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name.strip():
            raise forms.ValidationError("Name cannot be empty.")
        return name

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email or "@" not in email:
            raise forms.ValidationError("Enter a valid email address.")
        return email

    # def clean_rank(self):
    #     rank = self.cleaned_data.get('rank')
    #     if rank is not None and rank < 0:
    #         raise forms.ValidationError("Rank cannot be negative.")
    #     return rank
    # def clean_rank(self):
    #     rank = self.cleaned_data.get('rank')
    #     if rank is not None:
    #         rank = int(rank)
    #     raise forms.ValidationError("Rank must be a number.")
    #     if rank < 0:
    #         raise forms.ValidationError("Rank cannot be negative.")
    #     return rank


    # ✅ Correct save method
    def save(self, commit=True):
        student_profile = super().save(commit=False)

        if self.user:
            full_name = self.cleaned_data.get('name').split(" ", 1)
            self.user.first_name = full_name[0]
            self.user.last_name = full_name[1] if len(full_name) > 1 else ""
            self.user.email = self.cleaned_data.get('email')
            if commit:
                self.user.save()

        if commit:
            student_profile.save()
        return student_profile

class FacultyProfileForm(forms.ModelForm):
    class Meta:
        model = FacultyProfile
        fields = ['first_name', 'last_name', 'email' , 'degree', 'designation', 'specialization', 'photo', 'rank',  'subjects', 
                 'employee_id', 'date_of_birth']
widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
          }

def __init__(self, *args, **kwargs):
            user = kwargs.pop('user', None)
            super().__init__(*args, **kwargs)

def save(self, commit=True, user=None):
             profile = super().save(commit=False)

             if user:
         # Pre-fill user details
                 self.fields['first_name'].initial = user.first_name
                 self.fields['last_name'].initial = user.last_name
                 self.fields['email'].initial = user.email
             if user:
                 user.first_name = self.cleaned_data['first_name']
                 user.last_name = self.cleaned_data['last_name']
                 user.email = self.cleaned_data['email']
             if commit:
                 user.save()
                 profile.user = user
                 profile.save()
             return profile


#         # Apply classes
#         for field in self.fields.values():
#             field.widget.attrs.update({'class': 'form-control mb-2'})

#         if user:
#             self.fields['name'].initial = f"{user.first_name} {user.last_name}"
#             self.fields['email'].initial = user.email

#             def save(self, commit=True, user=None):
#                 faculty_profile = super().save(commit=False)

#             if user:
#                 full_name = self.cleaned_data.get('name').split(" ", 1)
#                 user.first_name = full_name[0]
#                 user.last_name = full_name[1] if len(full_name) > 1 else ""
#                 user.email = self.cleaned_data.get('email')

#         if commit:
#             user.save()

# if commit:
#     faculty_profile.save()
#     return faculty_profile

def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)  # store user
        super().__init__(*args, **kwargs)

        # Apply Bootstrap classes
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control mb-2'})

        if self.user:
            self.fields['name'].initial = f"{self.user.first_name} {self.user.last_name}"
            self.fields['email'].initial = self.user.email

    # ✅ Validations
def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name.strip():
            raise forms.ValidationError("Name cannot be empty.")
        return name

def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email or "@" not in email:
            raise forms.ValidationError("Enter a valid email address.")
        return email

def clean_rank(self):
        rank = self.cleaned_data.get('rank')
        if rank is not None and rank < 0:
            raise forms.ValidationError("Rank cannot be negative.")
        return rank

    # ✅ Correct save method
def save(self, commit=True):
        faculty_profile = super().save(commit=False)

        if self.user:
            full_name = self.cleaned_data.get('name').split(" ", 1)
            self.user.first_name = full_name[0]
            self.user.last_name = full_name[1] if len(full_name) > 1 else ""
            self.user.email = self.cleaned_data.get('email')
            if commit:
                self.user.save()

        if commit:
            faculty_profile.save()
        return faculty_profile

from .models import MedicalReport

class MedicalReportForm(forms.ModelForm):
    class Meta:
        model = MedicalReport
        fields = ['title', 'file']

from .models import Course

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_code', 'course_name']

from .models import Subject
class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["student", "name", "subject_type"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "subject_type": forms.Select(attrs={"class": "form-control"}),
        }
from .models import Course, StudentDepartment

class StudentDepartmentForm(forms.ModelForm):
    class Meta:
        model = StudentDepartment
        fields = ["department"]

from .models import Attendance
class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student_name', 'date', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'student_name': forms.TextInput(attrs={'placeholder': 'Enter Student Name', 'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

from .models import AcademicPerformance

class AcademicPerformanceForm(forms.ModelForm):
    class Meta:
        model = AcademicPerformance
        fields = ["academic_marks", "extracurricular_marks", "cocurricular_marks", "grace_marks"]

from .models import AttendanceTracker

class AttendanceTrackerForm(forms.ModelForm):
    class Meta:
        model = AttendanceTracker
        fields = ["student", "subject", "date", "status"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }

from .models import Grade

class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['student', 'subject', 'exam_name', 'grade']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'exam_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Midterm'}),
            'grade': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'A, B, C...'}),
        }

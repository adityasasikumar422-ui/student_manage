from django import forms
from .models import Student
# from .models import Student, StudentProfile, FacultyProfile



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
    roll_number = forms.CharField(max_length=10, required=True)
    course = forms.CharField(max_length=100, required=True)
    student_number = forms.IntegerField(required=True)
    field_of_study = forms.CharField(max_length=50, required=True)
    gpa = forms.FloatField(required=False)

    class Meta(UserRegisterForm.Meta):
         model = CustomUser
         fields = UserRegisterForm.Meta.fields  # username, email, password1, password2

    def save(self, commit=True):
         user = super().save(commit=False)
         user.is_student = True   # assuming your CustomUser has this flag
         if commit:
             user.save()
             # create student & student profile
             student = Student.objects.create(
                 student_number=self.cleaned_data["student_number"],
                 first_name=user.username,  # you can extend to take from form
                 last_name="",
                 email=self.cleaned_data["email"],
                 field_of_study=self.cleaned_data["field_of_study"],
                 gpa=self.cleaned_data.get("gpa", 0.0),
             )
             StudentProfile.objects.create(
                 user=user,
                 student=student,
                 roll_number=self.cleaned_data["roll_number"],
                 course=self.cleaned_data["course"],
             )
         return user


# # ---------------------------
# # Faculty Registration Form
# # ---------------------------
class FacultyRegistrationForm(UserRegisterForm):
     faculty_id = forms.CharField(max_length=20, required=True)
     department = forms.CharField(max_length=100, required=True)
     designation = forms.CharField(max_length=50, required=True)

     class Meta(UserRegisterForm.Meta):
         model = CustomUser
         fields = UserRegisterForm.Meta.fields

     def save(self, commit=True):
         user = super().save(commit=False)
         user.is_faculty = True   # assuming CustomUser has this flag
         if commit:
             user.save()
             # create faculty profile
             FacultyProfile.objects.create(
                user=user,
                faculty_id=self.cleaned_data["faculty_id"],
                department=self.cleaned_data["department"],
                designation=self.cleaned_data["designation"],
             )
         return user


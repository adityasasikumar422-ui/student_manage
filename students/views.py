from django.http import HttpResponseRedirect
from django.shortcuts import render,redirect,reverse
from django.urls import reverse
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Student
from .forms import StudentForm
from rest_framework.permissions import IsAuthenticated

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth import get_user_model
from .models import CustomUser
# from django.contrib.auth.forms import PasswordResetForm
# from django.core.mail import send_mail
from django.conf import settings
from django.core.mail import send_mail
from .forms import StudentRegistrationForm, FacultyRegistrationForm
from .models import StudentProfile, FacultyProfile
from django.contrib.auth.models import User
import random, string
from .models import StudentProfile
from .forms import StudentProfileForm



# CustomUser = get_user_model()

# Student Registration View
# def student_register(request):
#     if request.method == "POST":
#         form = StudentRegistrationForm(request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.is_student = True   # Custom field in CustomUser
#             user.save()

#             # Create StudentProfile linked to user
#             StudentProfile.objects.create(
#                 user=user,
#                 roll_number=form.cleaned_data.get("roll_number"),
#                 course=form.cleaned_data.get("course"),
#                 student_number=form.cleaned_data.get("student_number"),
#                 first_name=form.cleaned_data.get("first_name"),
#                 last_name=form.cleaned_data.get("last_name"),
#                 email=form.cleaned_data.get("email"),
#                 field_of_study=form.cleaned_data.get("field_of_study"),
#                 gpa=form.cleaned_data.get("gpa"),
#             )

#             messages.success(request, "Student registered successfully!")
#             login(request, user)  # Auto login
#             return redirect("index")
#     else:
#         form = StudentRegistrationForm()

#     return render(request, "registration/student_register.html", {"form": form})
# from django.contrib.auth.hashers import make_password
from students.models import CustomUser
from django.contrib import messages
def student_register(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)

            # get password safely
            password = form.cleaned_data.get("password1")
            student.set_password(password)

            # set required fields
            student.is_student = True
            student.is_active = True
            student.user_type = "student"  # fixed role

            student.save()
            messages.success(request, "Student created successfully!")
            return redirect("student_login")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = StudentRegistrationForm()
    
    return render(request, "registration/student_register.html", {"form": form})
 
            #  user = form.save()
            #  login(request, user)
            #  return redirect("student_login")
        # if request.method == "POST":
        # username = request.POST['username']
        # password = request.POST['password']
        # email = request.POST['email']

        # Create student user
        # user = CustomUser.objects.create(
        #     username=username,
        #     email=email,
        #     password=make_password(password),  # hash password
        #     user_type="Student"
        # )
        # return redirect("student_login")
    # else:
    #     form = StudentRegistrationForm()
    # return render(request, "registration/student_register.html", {"form": form})

# from .forms import FacultyRegistrationForm
# from students.models import CustomUser
# from django.contrib import messages
# def faculty_register(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         # if not username or not password:
#         #     messages.error(request, "Both username and password are required.")
#         #     return redirect("faculty_register")

#         # if CustomUser.objects.filter(username=username).exists():
#         #     messages.error(request, "Username already exists")
#         #     return redirect("faculty_register")
        
#         user = CustomUser.objects.create_user(
#              username=username,
#              password=password,
#         )
#         # user.is_faculty = True   # 👈 mark as faculty
#         # user.save()

#         form = FacultyRegistrationForm(request.POST)
#         if form.is_valid():
#             # form.save()
#             faculty = form.save(commit=False)
#             password = form.cleaned_data.get("password")
#             faculty.set_password(password)  # hash password
#             # faculty.set_password(form.cleaned_data["password"])
#             form.cleaned_data.get("password")
#             faculty.is_staff = True         # if faculty should access admin
#             faculty.is_active = True        # make sure user is active
#             faculty.role = "faculty"        # if your model has a role field
#             user.save()
#             messages.success(request, "Faculty registered successfully! Please login.")
#             return redirect("faculty_login")   # ✅ after successful registration
#         else:
#             messages.error(request, "Please correct the errors below.")
#     else:
#         form = FacultyRegistrationForm()
    
#     return render(request, "registration/faculty_register.html", {"form": form})

def faculty_register(request):
    if request.method == "POST":
        print(request.POST)
        form = FacultyRegistrationForm(request.POST)
        if form.is_valid():
            print("form is valid")
            faculty = form.save(commit=False)

            # get password safely
            password = form.cleaned_data.get("password1")
            print(password)
            faculty.set_password(password)  # hash password

            # set required fields
            faculty.is_faculty = True
            faculty.is_staff = True
            faculty.is_active = True
            faculty.user_type = "faculty"  # if you have a role field

            faculty.save()
            messages.success(request, "Faculty created successfully!")
            return redirect("faculty_login")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = FacultyRegistrationForm()
    
    return render(request, "registration/faculty_register.html", {"form":form})
# # Faculty Registration View
# def faculty_register(request):
#     if request.method == "POST":
#         form = FacultyRegistrationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Faculty registered successfully ✅ You can now log in")
#             return redirect("faculty_login")
#         else:
#             messages.error(request, "Registration failed. Please correct the errors ❌")
#     else:
#         form = FacultyRegistrationForm()

#         return render(request, "registration/faculty_register.html", {"form": form})

    #         user = form.save(commit=False)
    #         user.is_faculty = True   # Custom field in CustomUser
    #         user.save()

    #         # Create FacultyProfile linked to user
    #         FacultyProfile.objects.create(
    #             user=user,
    #             faculty_id=form.cleaned_data.get("faculty_id"),
    #             department=form.cleaned_data.get("department"),
    #             designation=form.cleaned_data.get("designation"),
    #         )

    #         messages.success(request, "Faculty registered successfully!")
    #         login(request, user)  # Auto login
    #         return redirect("index")
    # else:
    #     form = FacultyRegistrationForm()

    # return render(request, "registration/faculty_register.html", {"form": form})


from django.template.loader import get_template, TemplateDoesNotExist
def user_login(request):
    if request.method == "POST":
         # print("hello world1")
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get("user_type")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('index')  # Redirect after successful login
        else:
            messages.error(request, "Invalid username or password.")

        # if user is not None:
        #     if user.user_type == "student" and user_type == "Student":
        #         login(request, user)
        #         return redirect("student_home")
        #     elif user.user_type == "faculty" and user_type == "Faculty":
        #         login(request, user)
        #         return redirect("faculty_home")
        #     elif user.is_superuser and user_type == "Admin":
        #         login(request, user)
        #         return redirect("index")
        #     else:
        #         messages.error(request, "Invalid user type for this account")
        # else:
        #     messages.error(request, "Invalid username or password")

    
        
        # if user is not None:
        #     token, created = Token.objects.get_or_create(user=user)
        #     return Response({"token": token.key})

    return render(request, 'students/login.html')
    #print("hello world")

    #render(request, 'students/login.html')

# # User type selection view
# def choose_login(request):
#     return render(request, "students/login.html")

# def student_login(request):
#     return render(request, "student_login.html")
# Student login
def student_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            messages.error(request, "Please enter both username and password")
            return render(request, "student_login.html")

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Check if the user is a student
            if getattr(user, "is_student", False):  # use getattr to avoid AttributeError
                login(request, user)
                return redirect("student_home")  # student dashboard
            else:
                messages.error(request, "You are not authorized as student")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "student_login.html")

# def student_login(request):
#     print("Hello World")
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         user = authenticate(request, username=username, password=password)

#         if user is not None and getattr(user, "is_student", False):
#             login(request, user)
#             return redirect("student_home")   # redirect to student dashboard
#         else:
#             messages.error(request, "Invalid student credentials")
#             return redirect("student_login")
#             # return render(request, "student_login.html")  # back to login form


#     return render(request, "student_login.html")  # when GET request
from .models import StudentCourseEnrollment
def student_home(request):
    enrollment = StudentCourseEnrollment.objects.filter(student=request.user).first()
    subjects = enrollment.subjects.all() if enrollment else []
    section = request.GET.get("section", "dashboard")
    context = {
        "section": section,
        "enrollment": enrollment,
        "subjects": subjects,
    }
    # return render(request, "templates/student_home.html", {"enrollment": enrollment, "subjects": subjects})
    return render(request, "templates/student_home.html", context)
    # return render(request, "student_home.html")

# Show student's courses
def my_courses(request):
    # student = request.user
    user = request.user 

    # Step 2: Get the Student object linked to this user
    student = get_object_or_404(Student, user=user)
    # enrollment = StudentCourseEnrollment.objects.filter(student=request.user).first()
    enrollments = StudentCourseEnrollment.objects.filter(student=student)
    # return render(request, "templates/my_courses.html", {"enrollment": enrollment})
    # courses = request.user.courses_enrolled.all()
    student = Student.objects.get(user=request.user)
    courses = student.courses.all()   # if ManyToManyField
    courses = [enrollment.course for enrollment in enrollments]
    courses = Course.objects.filter(faculty=request.user)
    try:
        student_dept = request.user.student_department
        courses = Course.objects.filter(department=student_dept.department)
    except StudentDepartment.DoesNotExist:
        courses = []
        messages.warning(request, "You haven’t opted for any department yet.")
    return render(request, "my_courses.html", {"courses": courses})

# Show student's subjects
def my_subjects(request):
    subjects = request.user.enrolled_subjects.all()
    #  enrollment = StudentCourseEnrollment.objects.filter(student=request.user).first()
    #  subjects = enrollment.subjects.all() if enrollment else []
    #  return render(request, "templates/my_subjects.html", {"subjects": subjects})
    return render(request, "my_subjects.html", {"subjects": subjects})

# def my_subjects(request):
    #  return render(request, "my_subjects.html")
from django.contrib.auth.decorators import login_required
def assignments(request):
    return render(request, "student_home/assignments.html")

def grades(request):
    return render(request, "student_home/grades.html")

def attendance(request):
    # attendance_records = Attendance.objects.filter(student=request.user.student)
    return render(request, "student_home/attendance.html", {"records": attendance_records})

@login_required
def profile(request):
    return render(request, "student_home/profile.html")
# def faculty_login(request):
#      if request.method == "POST":
#          username = request.POST.get("username")
#          password = request.POST.get("password")

#          # Temporary static credentials for faculty
#          if username == "faculty123" and password == "pass123":
#              return render(request, "faculty_home.html", {"username": username})
#          else:
#              error = "Invalid credentials! Try again."
#              return render(request, "faculty_login.html", {"error": error})

#      return render(request, "faculty_login.html")
from django.contrib.auth.hashers import check_password

# def faculty_login(request):
#      if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")
#         # print(username)
#         # print(password)
#         # A = CustomUser.objects.filter(username=username).first()
#         # print(A.password)
#         # A.set_password("faculty123")
#         # if check_password('faculty123', A.password):
#         #    print("B")
#         # user = authenticate(request, username=username, password='faculty123')
#         # print(user)


#         user = authenticate(request, username=username, password=password)
        
#         if user is not None:
#             if user.is_faculty: 
#             #  print("C")
#              login(request, user)
#              return redirect("faculty_home")   # redirect to faculty dashboard
#         else:
#              messages.error(request, "Invalid credentials")

#      return render(request, "faculty_login.html")

def faculty_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            messages.error(request, "Please enter both username and password")
            return render(request, "faculty_login.html")

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Check if the user is a faculty
            if getattr(user, "is_faculty", False):  # use getattr to avoid AttributeError
                login(request, user)
                return redirect("faculty_home")  # faculty dashboard
            else:
                messages.error(request, "You are not authorized as faculty")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "faculty_login.html")

# def faculty_home(request):
#     return render(request, "faculty_home.html")

# def student_login(request):
#     if request.method == "POST":
#         email = request.POST['email']
#         password = request.POST['password']
#         user = authenticate(request, email=email, password=password)

#         if user and user.is_student:
#             login(request, user)
#             return redirect('student_dashboard')
#         else:
#             return render(request, 'accounts/login.html', {'error': 'Invalid student credentials'})

#     return render(request, 'accounts/login.html')

# def student_login(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)

#         if user and user.is_student:
#             login(request, user)
#             return redirect('student_dashboard')
#         else:
#             return render(request, 'student_login.html', {'error': 'Invalid student credentials'})

#     return render(request, 'student_login.html')


# def faculty_login(request):
#     if request.method == "POST":
#         email = request.POST['email']
#         password = request.POST['password']
#         user = authenticate(request, email=email, password=password)

#         if user and user.is_faculty:
#             login(request, user)
#             return redirect('faculty_dashboard')
#         else:
#             return render(request, 'accounts/login.html', {'error': 'Invalid faculty credentials'})

#     return render(request, 'accounts/login.html')

# def faculty_login(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)

#         if user and user.is_faculty:
#             login(request, user)
#             return redirect('faculty_dashboard')
#         else:
#             return render(request, 'students/faculty_login.html', {'error': 'Invalid faculty credentials'})

#     return render(request, 'students/faculty_login.html')


# def forgot_password(request):
#     if request.method == "POST":
#         email = request.POST.get('email')
#         form = PasswordResetForm(request.POST)
#         if form.is_valid():
#             form.save(
#                 request=request,
#                 use_https=request.is_secure(),
#                 from_email=settings.DEFAULT_FROM_EMAIL,
#                 email_template_name='students/password_reset_email.html'
#             )
#             messages.success(request, "Password reset email sent.")
#             return redirect('login')
#     else:
#         form = PasswordResetForm()

#     return render(request, 'students/forgot_password.html', {'form': form})

# class EmailBackend(ModelBackend):
#    def authenticate(self, username=None, password=None, **kwargs):
#       UserModel = get_user_model()
#       try:
#          user = UserModel.objects.get(email_=_username)
#       except UserModel.DoesNotExist:
#          return None
#       else:
#          if user.check_password(password):
#             return user
#          return None
  
# def doLogin(request):
#    if request.methord == "POST":
#       user = EmailBackend().authenticate(request,
#                                          username=request.POST.get('email'),
#                                          password=request.POST.get('password'))

#     if user != None:
#    login(request, user)
#    if user.user_type == '1':
#       return redirect(reverse('Students'))
   
# return HttpResponse('dologin')

def student_list(request):
    student_list = Student.objects.all()
    paginator = Paginator(student_list, 10)  # Show 10 students per page

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'templates/student_list.html', {'page_obj': page_obj})

def faculty_list(request):
    faculty = CustomUser.objects.filter(user_type="faculty")
    return render(request, "templates/faculty_list.html", {"faculty": faculty})

def forgot_password(request):
    # your forgot password view logic here
    return render(request, 'students/forgot_password.html')


# Create your views here.
def index(request):
  return render(request, 'students/index.html', {
    'students': Student.objects.all()
  })


def view_student(request, id):
  return HttpResponseRedirect(reverse('index'))


def add(request):
  if request.method == 'POST':
    form = StudentForm(request.POST)
    if form.is_valid():
      new_student_number = form.cleaned_data['student_number']
      new_first_name = form.cleaned_data['first_name']
      new_last_name = form.cleaned_data['last_name']
      new_email = form.cleaned_data['email']
      new_field_of_study = form.cleaned_data['field_of_study']
      new_gpa = form.cleaned_data['gpa']

      new_student = Student(
        student_number=new_student_number,
        first_name=new_first_name,
        last_name=new_last_name,
        email=new_email,
        field_of_study=new_field_of_study,
        gpa=new_gpa
      )
      new_student.save()
      return render(request, 'students/add.html', {
        'form': StudentForm(),
        'success': True
      })
  else:
    form = StudentForm()
  return render(request, 'students/add.html', {
    'form': StudentForm()
  })


def edit(request, id):
  if request.method == 'POST':
    student = Student.objects.get(pk=id)
    form = StudentForm(request.POST, instance=student)
    if form.is_valid():
      form.save()
      return render(request, 'students/edit.html', {
        'form': form,
        'success': True
      })
  else:
    student = Student.objects.get(pk=id)
    form = StudentForm(instance=student)
  return render(request, 'students/edit.html', {
    'form': form
  })


def delete(request, id):
  if request.method == 'POST':
    student = Student.objects.get(pk=id)
    student.delete()
  return HttpResponseRedirect(reverse('index'))

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

class HelloWorld(APIView):
   def get(self,request):
      return Response({"messages":"Hello World"})
   
   class AuthenticatedUserView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
    # Your authenticated user action
      return Response({"message": "Authenticated user action performed"})

from rest_framework import status

class LoginApiView(APIView):
  """
  View for logging in with username and password
  """

  def post(self, request):
    try:
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user:
           token, created = Token.objects.get_or_create(user=user)
           return Response(
              {
                 "message":"Login Successful",
                 "token":token.key
              },
              status=status.HTTP_200_OK
           )
        else:
           return Response(
              {
                 "message":"Invalid Credentials",
              },
              status=status.HTTP_403_FORBIDDEN
           )
    except:
       return Response(
              {
                 "message":"An unexpected Error occured",
              },
              status=status.HTTP_404_NOT_FOUND
           )
  


class AuthenticationView(APIView):
  """
  View for authetication using Token
  """

  permission_classes = [IsAuthenticated]

  def get(self, request):
    try:
        user = request.user
        if user:
           
           return Response(
              {
                 "message":"Login Successful",
                 "token":Token.key
              },
              status=status.HTTP_200_OK
           )
        else:
           return Response(
              {
                 "message":"Invalid Credentials",
              },
              status=status.HTTP_403_FORBIDDEN
           )
    except:
       return Response(
              {
                 "message":"An unexpected Error occured",
              },
              status=status.HTTP_404_NOT_FOUND
           )
  
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)

            # Generate a random password
            password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))

            # Create linked user account
            user = CustomUser.objects.create_user(
                username=student.roll_number,
                email=student.email,
                password=password,
                user_type="student"
            )
            student.user = user
            student.save()

            # Send email if checkbox selected
            if form.cleaned_data.get('send_email'):
                subject = "Your Student Account Has Been Created"
                message = f"""
                Dear {student.first_name},

                Your student account has been created successfully.

                Username: {user.username}
                Password: {password}

                You can log in at: http://yourdomain.com/login

                Regards,
                Student Management System
                """
                send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [student.email])

            return redirect("student_list")
    else:
        form = StudentForm()

    return render(request, "add.html", {"form": form})

from django.contrib.auth.decorators import login_required

@login_required
def student_home(request):
    return render(request, "student_home.html")

@login_required
def faculty_home(request):
    courses = request.user.courses.all()
    return render(request, "faculty_home.html")

def redirect_user_home(request):
    if request.user.user_type == "student":
        return redirect("student_home")
    elif request.user.user_type == "faculty":
        return redirect("faculty_home")
    else:
        return redirect("default_home")  # fallback
    
@login_required
def redirect_home(request):
    if request.user.user_type == "student":
        return redirect("student_home")
    else:
        return redirect("faculty_home")

from django.shortcuts import render, redirect, get_object_or_404
from .models import Subject, StudentSubjectEnrollment
from django.contrib.auth.decorators import login_required

@login_required
def manage_electives(request):
    if request.user.user_type != "faculty":
        return redirect("student_home")

    subjects = Subject.objects.filter(faculty=request.user, subject_type="elective")

    return render(request, "faculty/manage_electives.html", {"subjects": subjects})

@login_required
def assign_elective(request, subject_id, student_id):
    subject = get_object_or_404(Subject, id=subject_id)
    StudentSubjectEnrollment.objects.get_or_create(student_id=student_id, subject=subject)
    return redirect("manage_electives")

@login_required
def remove_elective(request, subject_id, student_id):
    enrollment = StudentSubjectEnrollment.objects.filter(student_id=student_id, subject_id=subject_id)
    enrollment.delete()
    return redirect("manage_electives") 

@login_required
def my_subjects(request):
    # Core subjects (through course enrollment)
    enrollments = StudentCourseEnrollment.objects.filter(student=request.user)
    core_subjects = Subject.objects.filter(course__in=[e.course for e in enrollments], subject_type="core")

    # Elective subjects (explicit enrollment)
    elective_subjects = Subject.objects.filter(
        id__in=StudentSubjectEnrollment.objects.filter(student=request.user).values("subject_id")
    )

    return render(request, "student_home/my_subjects.html", {"core_subjects": core_subjects, "elective_subjects": elective_subjects})

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Announcement
from .forms import AnnouncementForm


@login_required
def announcement(request):
    # if request.user.user_type != "faculty":
    # if request.user.is_faculty:
    #      return redirect("announcements")  # block students from creating announcements

    if request.method == "POST":
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            announcement = form.save(commit=False)
            announcement.created_by = request.user
            announcement.save()
            return redirect("announcements")
    else:
        form = AnnouncementForm()

    announcements = Announcement.objects.filter(posted_by=request.user).order_by("-date_posted")
    
    return render(request, "faculty/announcements.html", {"form": form, "announcements": announcements})

# from .models import StudentAnnouncement

# def student_announcement(request):
#     announcements = StudentAnnouncement.objects.all().order_by('-created_at')
#     return render(request, "student_home/student_announcement.html", {"announcements": announcements})

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser, Student

# @receiver(post_save, sender=CustomUser)
# def create_student_profile(sender, instance, created, **kwargs):
#     if created and instance.user_type == "student":  # adjust user_type logic as per your model
#         Student.objects.create(user=instance)

@login_required
def student_home(request):
    # courses = request.user.student.courses.all()
    if hasattr(request.user, "student"):
        courses = request.user.student.courses.all()
    else:
        courses = []
    # announcements = Announcement.objects.all().order_by("-created_on")[:5]  # latest 5
    announcements = Announcement.objects.all().order_by("-date_posted")
    return render(request, "student_home.html", {"announcements": announcements})

# students/views.py
import pandas as pd
from django.core.files.storage import FileSystemStorage
# from django.shortcuts import render, redirect
from .models import Attendance, Subject, CustomUser

def bulk_upload_attendance(request):
    if request.method == "POST" and request.FILES.get("file"):
        excel_file = request.FILES["file"]
        fs = FileSystemStorage()
        file_path = fs.save(excel_file.name, excel_file)
        df = pd.read_excel(fs.path(file_path))

        for _, row in df.iterrows():
            student = CustomUser.objects.get(id=row["student_id"])
            subject = Subject.objects.get(code=row["subject_code"])
            Attendance.objects.update_or_create(
                student=student,
                subject=subject,
                date=row["date"],
                defaults={"status": row["status"], "marked_by": request.user}
            )

        return redirect("faculty_home")   # redirect after upload

    return render(request, "faculty/bulk_upload_attendance.html")

# from .models import StudentAnnouncement

@login_required
def student_announcements(request):
    announcements = Announcement.objects.all().order_by("-date_posted")
    return render(request, "student_home/myannouncements.html", {"announcements": announcements})


@login_required
def manage_courses(request):
    courses = Course.objects.filter(faculty=request.user)
    return render(request, "faculty/manage_courses.html", {"courses" : courses})

def upload_assignments(request):
    return render(request, "faculty/upload_assignments.html")

from .models import Grade
from .forms import GradeForm

def student_grades(request):
    grades = Grade.objects.select_related("student", "course").all()
    
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_grades')
    else:
        form = GradeForm()
    return render(request, 'faculty/student_grades.html', {'form': form, 'grades': grades})
    # return render(request, "faculty/student_grades.html", {"grades": grades})

from .models import Attendance
from .forms import AttendanceForm

def attendance_records(request):
    if request.method == 'POST':
        student_name = request.POST.get("student_name")
        student_username = request.POST.get("student_username")
        date = request.POST.get("date")
        status = request.POST.get("status")
    # if student_username and student_name and date and status:
        Attendance.objects.create(
            student_name=student_name,
            student_username=student_username,
            date=date,
            status=status,
        )
        # form = AttendanceForm(request.POST)
        # if form.is_valid():
            # form.save()

        return redirect('attendance_records')  # reload page after save
    # else:
    #     form = AttendanceForm()

    # Filtering logic
    attendance_records = Attendance.objects.all().order_by('-date')
    student_name = request.GET.get("student_name")
    student_username = request.GET.get("student_username")
    date = request.GET.get("date")

    if student_name:
        attendance_records = attendance_records.filter(student_name__icontains=student_name)
    if student_username:
        attendance_records = attendance_records.filter(student_username__icontains=student_username)
    if date:
        attendance_records = attendance_records.filter(date=date)

    records = Attendance.objects.all().order_by('-date')
    # return render(request, "faculty/attendance_records.html", {'form': form},{'records': records})
    return render(request, 'faculty/attendance_records.html', {
        'records': records
    })

import openpyxl
from django.http import HttpResponse

def export_attendance_excel(request):
    student_name = request.GET.get("student_name")
    student_username = request.GET.get("student_username")
    date = request.GET.get("date")

    # Apply filters
    records = Attendance.objects.all().order_by('-date')
    if student_name:
        records = records.filter(student_name__icontains=student_name)
    if student_username:
        records = records.filter(student_username__icontains=student_username)
    if date:
        records = records.filter(date=date)

    # Create Excel workbook
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Attendance Records"

    # Headers
    sheet.append(["Student Username", "Student Name", "Date", "Status"])

    # Data rows
    for record in records:
        sheet.append([
            record.student_username,
            record.student_name,
            record.date.strftime('%Y-%m-%d'),
            record.status
        ])

    # HTTP Response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = 'attachment; filename=Attendance_Records.xlsx'
    workbook.save(response)
    return response

@login_required
def faculty_profile(request):
    return render(request, "faculty/faculty_profile.html")

from .forms import StudentProfileForm, FacultyProfileForm
@login_required
def profile(request):
    profile, created = StudentProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            profile.refresh_from_db()
            form = StudentProfileForm(instance=profile)
            return redirect('profile')
    else:
        form = StudentProfileForm(instance=profile)

    return render(request, 'student_home/profile.html', {'form': form, 'profile': profile})

@login_required
def faculty_profile(request):
     profile, created = FacultyProfile.objects.get_or_create(user=request.user)

     if request.method == 'POST':
        #  form = FacultyProfileForm(request.POST, request.FILES, instance=profile)
        form = FacultyProfileForm(request.POST or None, request.FILES or None, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
        return redirect('faculty_profile')
     else:
         form = FacultyProfileForm(instance=profile)

     return render(request, 'faculty/faculty_profile.html', {'form': form, 'profile': profile})

def student_profile_view(request):
    profile = request.user.student_profile
    return render(request, "student_profile.html", {"profile": profile})

def faculty_profile_view(request):
    profile = request.user.faculty_profile
    return render(request, "templates/faculty_profile.html", {"profile": profile})

# from .forms import StudentPhotoForm

@login_required
def edit_profile_photo(request):
    student = request.user.student
    if request.method == "POST":
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile")  # Adjust to your profile URL name
    else:
        form = StudentProfileForm(instance=profile)
    return render(request, "students/edit_photo.html", {"form": form})

@login_required
def profile(request):
    """Show student profile (read-only card)"""
    profile, created = StudentProfile.objects.get_or_create(user=request.user)
    return render(request, 'student_home/profile.html', {'profile': profile})


@login_required
def edit_student_profile(request):
    """Edit student profile"""
    profile, created = StudentProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')  # go back to profile view
    else:
        form = StudentProfileForm(instance=profile)

    return render(request, 'student_home/edit_student_profile.html', {'form': form})

from .models import FacultyProfile
from .forms import FacultyProfileForm

@login_required
def faculty_profile(request):
    """Show faculty profile (read-only card)"""
    profile, created = FacultyProfile.objects.get_or_create(user=request.user)
    return render(request, 'faculty/faculty_profile.html', {'profile': profile})


@login_required
def edit_faculty_profile(request):
    """Edit faculty profile"""
    profile, created = FacultyProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = FacultyProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('faculty_profile')  # back to profile view
    else:
        form = FacultyProfileForm(instance=profile)

    return render(request, 'faculty/edit_faculty_profile.html', {'form': form})

from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login') 

# students/decorators.py
from django.core.exceptions import PermissionDenied

def student_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.role == "student":
            return view_func(request, *args, **kwargs)
        raise PermissionDenied  # or redirect('student_login')
    return wrapper

def faculty_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.role == "faculty":
            return view_func(request, *args, **kwargs)
        raise PermissionDenied  # or redirect('faculty_login')
    return wrapper

from .models import Course
from .forms import CourseForm

# @login_required
# def add_course(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         description = request.POST.get("description")
#         Course.objects.create(
#             name=name,
#             description=description,
#             faculty=request.user   # current faculty
#         )
#         return redirect("faculty_home")
#     return render(request, "faculty/add_course.html")

from .models import Department, Course, StudentDepartment
from .forms import CourseForm, StudentDepartmentForm
from .models import Faculty
@login_required
def add_course(request, course_id=None):
    # If course_id is passed → edit existing course
    if course_id:
        course = get_object_or_404(Course, id=course_id)
    else:
        course = None  # For adding new course

    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            course = form.save(commit=False)

            # Get faculty profile (if applicable)
            faculty_profile = getattr(request.user, "faculty_profile", None)
            if faculty_profile is None:
                messages.error(request, "No faculty profile found for this user.")
                return redirect("manage_courses")

            # Assign logged-in faculty and department
            course.faculty = request.user
            course.department = faculty_profile.department

            course.save()
            messages.success(
                request,
                "Course updated successfully!" if course_id else "Course added successfully!"
            )
            return redirect("manage_courses")
    else:
        form = CourseForm(instance=course)

    return render(
        request,
        "faculty/add_course.html",
        {
            "form": form,
            "title": "Edit Course" if course_id else "Add New Course",
            "course": course,
        },
    )
# def add_course(request, course_id):
#     course = get_object_or_404(Course, id=course_id)

#     if request.method == "POST":
#         form = CourseForm(request.POST, instance=course)
#         if form.is_valid():
#             course = form.save(commit=False)

#             # Get faculty profile from user
#             faculty_profile = getattr(request.user, "faculty_profile", None)

#             if faculty_profile is None:
#                 messages.error(request, "No faculty profile found for this user.")
#                 return redirect("manage_courses")

#             course.faculty = request.user
#             course.department = faculty_profile.department  # ✅ now works

#             course.save()
#             messages.success(request, "Course added successfully!")
#             return redirect("manage_courses")
#     else:
#         form = CourseForm(instance=course)

#     return render(request, "faculty/add_course.html", {"form": form, "title": "Add New Course", "course": course})
# # def add_course(request):
#     # faculty_department = getattr(request.user, "faculty_profile", None).department  # assumes faculty profile has department
#     if request.method == "POST":
#         form = CourseForm(request.POST)
#         if form.is_valid():
#             course = form.save(commit=False)
#             course.faculty = request.user
#             course.department = faculty_profile.department  
#             course.save()
#             messages.success(request, "Course added successfully!")
#             return redirect("manage_courses")
#     else:
#         form = CourseForm()
#     return render(request, "faculty/add_course.html", {"form": form, "title": "Add New Course"})
    # return render(request, "faculty/add_course.html", {"form": form, "title": "Add New Course"})

@login_required
def choose_department(request):
    if request.method == "POST":
        form = StudentDepartmentForm(request.POST)
        if form.is_valid():
            student_dept, created = StudentDepartment.objects.update_or_create(
                student=request.user,
                defaults={"department": form.cleaned_data["department"]},
            )
            messages.success(request, f"You opted for {student_dept.department.name}")
            return redirect("my_courses")
    else:
        form = StudentDepartmentForm()
    return render(request, "student_home/choose_department.html", {"form": form})

@login_required
def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    print('A')
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect("manage_courses")
    else:
        form = CourseForm(instance=course)
    return render(request, "faculty/course_form.html", {"form": form, "title": "Edit Course"})

@login_required
def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    course.delete()
    print('A')
    return redirect("manage_courses")

@login_required
def enroll_course(request, course_id):
    course = Course.objects.get(id=course_id)
    course.students.add(request.user)
    return redirect("my_courses")

def available_courses(request):
    courses = Course.objects.exclude(students=request.user)  # only those not yet enrolled
    return render(request, "student_home/enroll_course.html", {"courses": courses})

# Show all subjects with Add/Remove buttons
def enrolled_subjects(request):
    subjects = Subject.objects.all()
    # enrolled = request.user.enrolled_subjects.all()
    if hasattr(request.user, "student"):
        enrolled = request.user.student.courses.all()
        # enrolled = request.user.student.enrolled_subjects.all()
    else:
        enrolled = []
    return render(request, "student_home/enrolled_subjects.html", {
        "subjects": subjects,
        "enrolled": enrolled
    })

# Add subject to student
# def add_subject(request, subject_id):
#     subject = get_object_or_404(Subject, id=subject_id)
#     subject.students.add(request.user)
#     messages.success(request, f"{subject.name} added to your subjects.")
#     return redirect("enrolled_subjects")

# Remove subject from student
def remove_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    subject.students.remove(request.user)
    messages.warning(request, f"{subject.name} removed from your subjects.")
    return redirect("enrolled_subjects")


# from .models import FacultyAttendance

# def attendance_page(request):
#     # student_attendance = StudentAttendance.objects.all()   # you already have this
#     faculty_attendance = FacultyAttendance.objects.all().order_by('-date')

#     return render(request, 'attendance_page.html', {
#         # 'student_attendance': student_attendance,
#         'faculty_attendance': faculty_attendance
#     })

from .models import Student, Attendance

@login_required
def mark_attendance(request):
    students = Student.objects.filter(faculty=request.user.faculty)

    if request.method == "POST":
        for student in students:
            status = request.POST.get(str(student.id), "Absent")
            Attendance.objects.create(
                student=student,
                faculty=request.user.faculty,
                status=status
            )
        return redirect("attendance_success")

    return render(request, "mark_attendance.html", {"students": students})

import openpyxl
from django.http import HttpResponse

@login_required
def download_attendance(request):
    student = request.user.student
    records = Attendance.objects.filter(student=student)

    # Create Excel workbook
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Attendance"

    # Headers
    ws.append(["Date", "Faculty", "Status"])

    # Data
    for record in records:
        ws.append([record.date, record.faculty.user.get_full_name(), record.status])

    # Response
    response = HttpResponse(content_type="application/ms-excel")
    response['Content-Disposition'] = f'attachment; filename={student.roll_no}_attendance.xlsx'
    wb.save(response)
    return response

from .models import MedicalReport

@login_required
def student_medical_reports(request):
    reports = MedicalReport.objects.filter(student=request.user)
    return render(request, 'students/medical_reports.html', {'reports': reports})
# from .models import Course, Enrollment

# def enroll_course(request, course_id):
#     course = get_object_or_404(Course, id=course_id)

#     # Check if already enrolled
#     enrollment, created = Enrollment.objects.get_or_create(
#         student=request.user,
#         course=course
#     )

#     if created:
#         messages.success(request, f"You have successfully enrolled in {course.course_name}.")
#     else:
#         messages.warning(request, f"You are already enrolled in {course.course_name}.")

#     return redirect("my_courses")

# def my_enrolled_courses(request):
#     enrollments = Enrollment.objects.filter(student=request.user)
#     return render(request, "student_home/enroll_course.html", {"enrollments": enrollments})

def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    enrollment, created = StudentCourseEnrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    if created:
        messages.success(request, f"You have successfully enrolled in {course.course_name}.")
    else:
        messages.warning(request, f"You are already enrolled in {course.course_name}.")

    return redirect("my_courses")


def my_enrolled_courses(request):
    enrollments = StudentCourseEnrollment.objects.filter(student=request.user)
    return render(request, "student_home/enroll_course.html", {"enrollments": enrollments})

from django.contrib import messages
from .forms import SubjectForm
from .models import Subject

from django.http import HttpResponseForbidden

from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Subject
from django.contrib import messages

def add_subject(request, subject_id):
    course = get_object_or_404(Course, id=subject_id)
    if request.method == "POST":
        subject_name = request.POST.get("subject_name")

        if subject_name:
            Subject.objects.create(subject_name=subject_name, course=course)  # ✅ assign course
            messages.success(request, f"Subject '{subject_name}' added to {course.course_name}")
            return redirect("manage_courses", subject_id=course.id)
        else:
            messages.error(request, "Subject name cannot be empty")

    return render(request, "faculty/add_subject.html", {"course": course})
  

    #     form = SubjectForm(request.POST)
    #     if form.is_valid():
    #         subject = form.save(commit=False)
    #         # form.save()
    #         # messages.success(request, "Subject added successfully.")
    #         if subject.course.faculty != request.user:
    #             return HttpResponseForbidden("You can't add subjects to this course.")
            
    #         subject.save()
    #         return redirect("manage_courses")  # Faculty's subject management page
    # else:
    #     form = SubjectForm()
    #     form.fields['course'].queryset = Course.objects.filter(faculty=request.user)
    # return render(request, "faculty/add_subject.html", {"form": form})

def student_subjects(request):
    subjects = request.user.subjects.all()
    return render(request, "student/my_subjects.html", {"subjects": subjects})


from .models import Grade, Course
from django.contrib.auth import get_user_model

User = get_user_model()

def faculty_grades(request):
    grades = Grade.objects.all()
    return render(request, "faculty_grades.html", {"grades": grades})
from .models import Grade, CustomUser, Course, Subject

def add_grade(request):
    students = CustomUser.objects.filter(is_student=True)
    courses = Course.objects.all()
    subjects = Subject.objects.all()  # ✅ define subjects outside any if block

    if request.method == "POST":
        student_id = request.POST.get("student")
        course_id = request.POST.get("course")
        subject_name = request.POST.get("subject")  # ✅ typeable field
        exam_name = request.POST.get("exam_name")
        grade_value = request.POST.get("grade")
        date = request.POST.get("date")

        # ✅ Get or create subject (since it's typeable)
        subject, _ = Subject.objects.get_or_create(subject_name=subject_name)

        Grade.objects.create(
            student_id=student_id,
            course_id=course_id,
            subject=subject,
            exam_name=exam_name,
            grade=grade_value,
            date=date,
        )

        messages.success(request, "✅ Grade added successfully!")
        return redirect("student_grades")

    return render(
        request,
        "faculty/add_grade.html",
        {
            "students": students,
            "courses": courses,
            "subjects": subjects,  # ✅ always passed to template
        },
    )
# def add_grade(request):
#     if request.method == "POST":
#         student_id = request.POST.get("student")
#         course_id = request.POST.get("course")
#         grade_value = request.POST.get("grade")
#         exam_name = request.POST.get("exam_name")
#         subject_id = request.POST.get("subject")
#         date = request.POST.get("date")

#         # student = get_object_or_404(User, id=student_id)
#         # course = get_object_or_404(Course, id=course_id)
#         students = CustomUser.objects.filter(user_type='student')
#         courses = Course.objects.all()
#         subjects = Subject.objects.all()

#         Grade.objects.create(student=student, course=course, grade=grade_value, subject_id=subject_id,  exam_name=exam_name, date=date)
#         return redirect("student_grades")

#     students = User.objects.filter(is_student=True)  # adjust if you have role field
#     courses = Course.objects.all()
#     return render(request, "faculty/add_grade.html", {"students": students, "courses": courses, "subjects": subjects})


def edit_grade(request, grade_id):
    grade = get_object_or_404(Grade, id=grade_id)
    students = CustomUser.objects.filter(is_student=True)
    courses = Course.objects.all()
    subjects = Subject.objects.all()

    if request.method == "POST":
        student_id = request.POST.get("student")
        course_id = request.POST.get("course")
        grade_value = request.POST.get("grade")
        grade.subject_id = request.POST.get("subject")
        grade.exam_name = request.POST.get("exam_name")
        grade.date = request.POST.get("date")

        grade.student = get_object_or_404(User, id=student_id)
        grade.course = get_object_or_404(Course, id=course_id)
        grade.grade = grade_value
        grade.save()
        return redirect("student_grades")

    # students = User.objects.filter(is_student=True)
    # courses = Course.objects.all()
    return render(request, "faculty/edit_grade.html", {"grade": grade, "students": students, "courses": courses, "subjects": subjects})

from .models import AcademicPerformance, Student
from .forms import AcademicPerformanceForm

@login_required
def update_performance(request, student_id):
    # if not request.user.is_staff:  # only faculty
    #     return HttpResponseForbidden("Only faculty can update performance")

    student = get_object_or_404(Student, id=student_id)
    performance, created = AcademicPerformance.objects.get_or_create(student=student)

    if request.method == "POST":
        marks = request.POST.get("marks")
        student.performance = marks   # example field
        student.save()
        messages.success(request, f"Performance updated for {student.user.username}")
        return redirect("faculty_home")
        # form = AcademicPerformanceForm(request.POST, instance=performance)
        # if form.is_valid():
            # form.save()
            # return redirect(request, "faculty/update_performance", student_id=student.id)
    else:
        form = AcademicPerformanceForm()
        # form = AcademicPerformanceForm(instance=performance)

    return render(
        request,
        "faculty/update_performance.html",
        {"form": form, "student": student, "performance": performance},
    )

@login_required
def student_performance(request):
    if not hasattr(request.user, "student"):
         return HttpResponseForbidden("Only students can view performance")

    performance = getattr(request.user.student, "performance", None)
    return render(request, "my_performance.html", {"performance":performance})

from .models import AttendanceTracker
from .forms import AttendanceTrackerForm

@login_required
def faculty_attendance_tracker(request):
    if not request.user.is_staff:  # only faculty can access
        return HttpResponseForbidden("Only faculty can manage attendance.")

    if request.method == "POST":
        form = AttendanceTrackerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("faculty_attendance_tracker")
    else:
        form = AttendanceTrackerForm()

    records = AttendanceTracker.objects.all().order_by("-date")
    return render(request, "faculty/attendance_tracker.html", {"form": form, "records": records})

@login_required
def student_attendance(request):
    if not hasattr(request.user, "student"):
        return HttpResponseForbidden("Only students can view attendance.")

    records = AttendanceTracker.objects.filter(student=request.user.student).order_by("-date")
    return render(request, "student_home/attendance_records.html", {"records": records})

from .models import Student

def student_list(request):
    students = Student.objects.select_related("user").all()
    return render(request, "student_list.html", {"students": students})
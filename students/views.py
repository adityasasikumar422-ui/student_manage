from django.http import HttpResponseRedirect
from django.shortcuts import render,redirect,reverse
from django.urls import reverse
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Student
from .forms import StudentForm
from rest_framework.permissions import IsAuthenticated

from django.shortcuts import render, redirect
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



CustomUser = get_user_model()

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

def student_register(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("student_home")
    else:
        form = StudentRegistrationForm()
    return render(request, "student_register.html", {"form": form})

# Faculty Registration View
def faculty_register(request):
    if request.method == "POST":
        form = FacultyRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_faculty = True   # Custom field in CustomUser
            user.save()

            # Create FacultyProfile linked to user
            FacultyProfile.objects.create(
                user=user,
                faculty_id=form.cleaned_data.get("faculty_id"),
                department=form.cleaned_data.get("department"),
                designation=form.cleaned_data.get("designation"),
            )

            messages.success(request, "Faculty registered successfully!")
            login(request, user)  # Auto login
            return redirect("index")
    else:
        form = FacultyRegistrationForm()

    return render(request, "registration/faculty_register.html", {"form": form})


from django.template.loader import get_template, TemplateDoesNotExist
def user_login(request):
    if request.method == "POST":
         # print("hello world1")
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get("user_type")

        user = authenticate(request, username=username, password=password)

        # if user:
        #     login(request, user)
        #     return redirect('index')  # Redirect after successful login
        # else:
        #     messages.error(request, "Invalid username or password.")

        if user is not None:
            if user.user_type == "student" and user_type == "Student":
                login(request, user)
                return redirect("student_home")
            elif user.user_type == "faculty" and user_type == "Faculty":
                login(request, user)
                return redirect("faculty_home")
            elif user.is_superuser and user_type == "Admin":
                login(request, user)
                return redirect("index")
            else:
                messages.error(request, "Invalid user type for this account")
        else:
            messages.error(request, "Invalid username or password")

    
        
        # if user is not None:
        #     token, created = Token.objects.get_or_create(user=user)
        #     return Response({"token": token.key})

    return render(request, 'students/login.html')
    #print("hello world")

    #render(request, 'students/login.html')

# User type selection view
def choose_login(request):
    return render(request, "students/login.html")

# def student_login(request):
#     return render(request, "student_login.html")
# Student login
def student_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and getattr(user, "is_student", False):
            login(request, user)
            return redirect("index")   # redirect to student dashboard
        else:
            messages.error(request, "Invalid student credentials")

    return render(request, "students/student_login.html")

def faculty_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Temporary static credentials for faculty
        if username == "faculty123" and password == "pass123":
            return render(request, "faculty_dashboard.html", {"username": username})
        else:
            error = "Invalid credentials! Try again."
            return render(request, "faculty_login.html", {"error": error})

    return render(request, "faculty_login.html")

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

    return render(request, 'students/student_list.html', {'page_obj': page_obj})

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


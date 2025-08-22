from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
  path('login/', views.user_login, name="login"),
  # path('logout/', views.user_logout, name='logout'),
  path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
  path('forgot-password/', views.forgot_password, name='forgot_password'),
  path('index', views.index, name='index'),
  path('<int:id>', views.view_student, name='view_student'),
  path('add/', views.add, name='add'),
  path('edit/<int:id>/', views.edit, name='edit'),
  path('delete/<int:id>/', views.delete, name='delete'),
  path('hello_world/', views.HelloWorld.as_view(), name='hello'),
  path('login_api/', views.LoginApiView.as_view(), name='login_api'),
  path('login/student/', views.student_login, name='student_login'),
  path('login/faculty/', views.faculty_login, name='faculty_login'),
  # path("login/student/", views.student_login, name="student_login"),
  # path("login/faculty/", views.faculty_login, name="faculty_login"),
  path("register/student/", views.student_register, name="student_register"),
  path("register/faculty/", views.faculty_register, name="faculty_register"),
  path('student/home/', views.student_home, name='student_home'),
  path('faculty/home/', views.faculty_home, name='faculty_home'),
  path('redirect-home/', views.redirect_home, name='redirect_home'),
  

]

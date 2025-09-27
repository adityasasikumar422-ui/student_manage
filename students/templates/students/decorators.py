# students/decorators.py
from django.shortcuts import redirect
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

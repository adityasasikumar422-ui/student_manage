# accounts/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser, StudentProfile, FacultyProfile

@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.is_student:
            StudentProfile.objects.create(user=instance)
        elif instance.is_faculty:
            FacultyProfile.objects.create(user=instance)

from .models import CustomUser, Faculty

# @receiver(post_save, sender=CustomUser)
# def create_faculty_profile(sender, instance, created, **kwargs):
#     if created and instance.user_type == "faculty":
#         Faculty.objects.create(user=instance)
from .models import CustomUser, Student

@receiver(post_save, sender=CustomUser)
def create_faculty_profile(sender, instance, created, **kwargs):
    if created and getattr(instance, "is_faculty", False):
        # create a profile or do other actions
        print("Faculty created:", instance.username)

@receiver(post_save, sender=CustomUser)
def create_student_profile(sender, instance, created, **kwargs):
    if created and getattr(instance, "is_student", False):  # adjust user_type logic as per your model
        Student.objects.create(user=instance)

# students/views.py
from django.shortcuts import redirect

def redirect_home(request):
    if request.user.role == "faculty":
        return redirect("faculty_home")
    elif request.user.role == "student":
        return redirect("student_home")
    return redirect("index")

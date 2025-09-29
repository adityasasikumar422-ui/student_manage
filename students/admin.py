from django.contrib import admin
# from .models import Student
from .models import CustomUser
# from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Course, Subject, StudentCourseEnrollment
from .models import Student, Subject, Course
# # Register your models here.
# admin.site.register(Student)

# class CustomUserAdmin(UserAdmin):
#     model = CustomUser
#     list_display = ['username', 'email', 'user_type', 'is_staff', 'is_active']
#     list_filter = ['user_type', 'is_staff', 'is_active']
#     fieldsets = UserAdmin.fieldsets + (
#         (None, {'fields': ('user_type',)}),
#     )
#     add_fieldsets = UserAdmin.add_fieldsets + (
#         (None, {'fields': ('user_type',)}),
#     )

admin.site.register(CustomUser)
admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(StudentCourseEnrollment)

class SubjectInline(admin.TabularInline):  # allow adding subjects inside course
    model = Subject
    extra = 1
from .models import MedicalReport

# class MedicalReportAdmin(admin.ModelAdmin):
#     list_display = ('title', 'student', 'uploaded_at')
#     search_fields = ('title', 'student__username')

# admin.site.register(MedicalReport, MedicalReportAdmin)

# class MedicalReportAdmin(admin.ModelAdmin):
#     list_display = ('title', 'student', 'uploaded_at')  # should match model fields

# admin.site.register(MedicalReport, MedicalReportAdmin)
# @admin.register(Subject)
# class SubjectAdmin(admin.ModelAdmin):
#     list_display = ("id", "name")

# @admin.register(Course)
# class CourseAdmin(admin.ModelAdmin):
#     list_display = ("id", "name")

# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ("id", "user")
#     filter_horizontal = ("subjects", "courses")

# @admin.register(Course)
# class CourseAdmin(admin.ModelAdmin):
#     list_display = ("name", "faculty", "description")
#     search_fields = ("name", "faculty__username")
#     inlines = [SubjectInline]   # show subjects inside course admin

# @admin.register(Subject)
# class SubjectAdmin(admin.ModelAdmin):
#     list_display = ("name", "code", "course", "faculty", "is_elective")
#     list_filter = ("is_elective", "course")
#     search_fields = ("name", "code")



from .models import Department, StudentProfile, FacultyProfile, Student, Faculty
admin.site.register(Department)
admin.site.register(StudentProfile)
admin.site.register(FacultyProfile)
admin.site.register(Student)
admin.site.register(Faculty)
from .models import Announcement

admin.site.register(Announcement)
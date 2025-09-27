from django.apps import AppConfig
# from django.apps import acc
# from django.apps import accounts.signals  # noqa: F401  # type: ignore





class StudentsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'students'

# accounts/apps.py

# class AccountsConfig(AppConfig):
#     name = 'accounts'

#     def ready(self):
#         import accounts.signals # This will connect the signal
class StudentsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'students'

    def ready(self):
        import students.signals
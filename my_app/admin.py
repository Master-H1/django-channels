from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser,HeartFailureTest, Notification
# Register your models here.

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'role', 'is_staff')
    
admin.site.register(HeartFailureTest)
admin.site.register(Notification)

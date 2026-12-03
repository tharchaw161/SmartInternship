
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, InternshipRequest


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'email',
        'student_id',
        'faculty',
        'role',
        'is_staff'
    )

    fieldsets = UserAdmin.fieldsets + (
        ('Internship Information', {
            'fields': ('role', 'student_id', 'faculty')
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Internship Information', {
            'fields': ('role', 'student_id', 'faculty')
        }),
    )

from .models import InternshipRequest


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'company_name',
        'internship_position',
        'status',
        'created_at'
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'student__username',
        'company_name',
        'internship_position'
    )

from django.contrib import admin
from .models import (
    User,
    Region,
    Institution,
 
    Comment,
    Assignment
)


# Register Region
@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, FraudReport


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    fieldsets = (
        (None, {
            'fields': ('username', 'password')
        }),
        ('Personal Info', {
            'fields': (
                'first_name',
                'last_name',
                'email',
                'gender',
                'region',
            )
        }),
        ('Permissions', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
        ('Role', {
            'fields': ('role',)
        }),
        ('Important Dates', {
            'fields': (
                'last_login',
                'date_joined',
            )
        }),
    )

    list_display = (
        'username',
        'email',
        'role',
        'region',
        'is_staff',
        'is_active',
    )

    list_filter = (
        'role',
        'gender',
        'region',
        'is_staff',
        'is_active',
    )

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )

# Register Institution
@admin.register(Institution)
class InstitutionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'category'
    )

    list_filter = (
        'category',
    )

    search_fields = (
        'name',
    )



# Register Complaint
@admin.register(FraudReport)
class FraudReportAdmin(admin.ModelAdmin):

    list_display = (
        'reference_number',
        'citizen',
        'institution',
        'title',
        'status',
        'priority',
        'created_at'
    )

    list_filter = (
        'status',
        'priority',
        'institution',
        'created_at'
    )

    search_fields = (
        'reference_number',
        'title',
        'description',
        'citizen__username'
    )

    readonly_fields = (
        'reference_number',
        'created_at'
    )



# Register Comment
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = (
        'report',
        'user',
        'citizen',
        'created_at'
    )

    search_fields = (
        'report__reference_number',
        'comment',
        'user__username'
    )

    readonly_fields = (
        'created_at',
    )


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):

    list_display = (
        'report',
        'officer',
        'assigned_by',
        'assigned_at'
    )

    list_filter = (
        'assigned_at',
        'officer',
    )

    search_fields = (
        'report__reference_number',
        'officer__username',
        'assigned_by__username'
    )

    readonly_fields = (
        'assigned_at',
    )
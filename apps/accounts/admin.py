from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class ShuleUserAdmin(UserAdmin):
    list_display = ("username", "get_full_name", "role", "school", "is_on_duty", "is_active")
    list_filter = ("role", "school", "is_on_duty", "is_active")
    search_fields = ("username", "first_name", "last_name", "phone")
    fieldsets = UserAdmin.fieldsets + (
        ("ShuleLog", {"fields": ("role", "school", "phone", "photo",
                                 "is_on_duty", "must_change_password")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("ShuleLog", {"fields": ("role", "school", "phone")}),
    )

from django.contrib import admin

from .models import School, SchoolSettings, Term


class SchoolSettingsInline(admin.StackedInline):
    model = SchoolSettings
    can_delete = False


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "subscription_status", "is_active", "created_at")
    list_filter = ("subscription_status", "is_active")
    search_fields = ("name", "code")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [SchoolSettingsInline]


@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ("name", "year", "school", "start_date", "end_date", "is_current")
    list_filter = ("school", "year", "is_current")

from django.conf import settings


def shulelog(request):
    schools = None
    user = getattr(request, "user", None)
    if user and user.is_authenticated and getattr(user, "is_super_admin", False):
        from apps.schools.models import School
        schools = School.objects.filter(is_active=True)
    return {
        "SITE_NAME": settings.SITE_NAME,
        "current_school": getattr(request, "school", None),
        "switchable_schools": schools,
    }

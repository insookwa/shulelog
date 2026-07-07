from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard(request):
    """Single dashboard route; the template branches on role."""
    user = request.user
    context = {}
    if user.is_super_admin:
        from apps.schools.models import School
        context["schools"] = School.objects.all()
        template = "dashboard/super_admin.html"
    elif user.is_school_admin:
        template = "dashboard/school_admin.html"
    elif user.is_gate_officer:
        template = "dashboard/gate.html"
    else:  # teacher, parent (parent portal comes later)
        template = "dashboard/teacher.html"
    return render(request, template, context)


@login_required
def suspended(request):
    return render(request, "core/suspended.html")

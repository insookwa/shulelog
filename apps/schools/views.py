from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

from apps.core.decorators import role_required
from .models import School


@login_required
@role_required("super_admin")
def switch_school(request, pk):
    """Super admin: act within a chosen school for this session."""
    school = get_object_or_404(School, pk=pk)
    request.session["active_school_id"] = school.pk
    messages.success(request, f"Now viewing {school.name}.")
    return redirect("core:dashboard")


@login_required
@role_required("super_admin")
def clear_school(request):
    request.session.pop("active_school_id", None)
    return redirect("core:dashboard")

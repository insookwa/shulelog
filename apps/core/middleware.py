from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse


class CurrentSchoolMiddleware:
    """Attach request.school for every authenticated request.

    - school_admin / teacher / gate_officer / parent -> their own school.
    - super_admin -> the school chosen via the session switcher, or None.
    All tenant-scoped queries go through request.school.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.school = None
        user = getattr(request, "user", None)
        if user and user.is_authenticated:
            if user.is_super_admin:
                school_id = request.session.get("active_school_id")
                if school_id:
                    from apps.schools.models import School
                    request.school = School.objects.filter(pk=school_id).first()
            else:
                request.school = user.school
        return self.get_response(request)


class ForcePasswordChangeMiddleware:
    """Users with must_change_password are locked to the password page."""

    EXEMPT_NAMES = {"accounts:force_password_change", "accounts:logout"}

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        if (
            user
            and user.is_authenticated
            and user.must_change_password
            and not request.path.startswith("/admin/")
        ):
            allowed = {reverse(name) for name in self.EXEMPT_NAMES}
            if request.path not in allowed:
                return redirect("accounts:force_password_change")
        return self.get_response(request)


class SchoolSubscriptionMiddleware:
    """Block non-super-admin users of suspended schools."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)
        if (
            user
            and user.is_authenticated
            and not user.is_super_admin
            and user.school
            and not user.school.is_operational
            and not request.path.startswith("/admin/")
        ):
            allowed = {reverse("accounts:logout"), reverse("core:suspended")}
            if request.path not in allowed:
                messages.warning(request, "This school account is currently suspended.")
                return redirect("core:suspended")
        return self.get_response(request)

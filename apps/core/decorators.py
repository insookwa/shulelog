from functools import wraps

from django.core.exceptions import PermissionDenied


def role_required(*roles):
    """Restrict a view to the given role strings. Superuser flag also passes."""

    def decorator(view):
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            user = request.user
            if not user.is_authenticated:
                raise PermissionDenied
            if user.is_superuser or user.role in roles:
                return view(request, *args, **kwargs)
            raise PermissionDenied
        return wrapped

    return decorator


def on_duty_required(view):
    """Kitchen scan pages: teacher on duty only (school_admin may also scan)."""

    @wraps(view)
    def wrapped(request, *args, **kwargs):
        user = request.user
        if user.is_authenticated and (
            user.can_scan_kitchen or user.is_school_admin or user.is_super_admin
        ):
            return view(request, *args, **kwargs)
        raise PermissionDenied
    return wrapped

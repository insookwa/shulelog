from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """CBV counterpart of role_required. Set `allowed_roles` on the view."""

    allowed_roles: tuple = ()

    def test_func(self):
        user = self.request.user
        return user.is_superuser or user.role in self.allowed_roles


class SchoolScopedQuerysetMixin:
    """Filters the queryset to request.school and stamps it on create.

    Requires the model to have a `school` FK. Raises if a non-super-admin
    somehow has no school, so cross-tenant leaks fail loudly.
    """

    school_field = "school"

    def get_school(self):
        school = getattr(self.request, "school", None)
        if school is None and not self.request.user.is_super_admin:
            raise PermissionDenied("No school bound to this account.")
        return school

    def get_queryset(self):
        qs = super().get_queryset()
        school = self.get_school()
        if school is None:
            return qs  # super_admin without a selected school sees all
        return qs.filter(**{self.school_field: school})

    def form_valid(self, form):
        if hasattr(form.instance, self.school_field):
            setattr(form.instance, self.school_field, self.get_school())
        return super().form_valid(form)

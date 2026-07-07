from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Flat user model with role constants (same pattern as SchoolMS)."""

    class Roles(models.TextChoices):
        SUPER_ADMIN = "super_admin", "Super Admin"
        SCHOOL_ADMIN = "school_admin", "School Admin"
        TEACHER = "teacher", "Teacher"
        GATE_OFFICER = "gate_officer", "Gate Officer"
        PARENT = "parent", "Parent"

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.TEACHER)
    school = models.ForeignKey(
        "schools.School",
        on_delete=models.CASCADE,
        null=True,
        blank=True,  # super_admin has no school
        related_name="users",
    )
    phone = models.CharField(max_length=15, blank=True, help_text="256XXXXXXXXX")
    photo = models.ImageField(upload_to="staff_photos/", blank=True)
    # Teachers only: unlocks the kitchen scan page while True.
    is_on_duty = models.BooleanField(default=False)
    must_change_password = models.BooleanField(default=True)

    class Meta:
        indexes = [models.Index(fields=["school", "role"])]

    def __str__(self):
        return self.get_full_name() or self.username

    # Role helpers
    @property
    def is_super_admin(self):
        return self.role == self.Roles.SUPER_ADMIN

    @property
    def is_school_admin(self):
        return self.role == self.Roles.SCHOOL_ADMIN

    @property
    def is_teacher(self):
        return self.role == self.Roles.TEACHER

    @property
    def is_gate_officer(self):
        return self.role == self.Roles.GATE_OFFICER

    @property
    def can_scan_kitchen(self):
        return self.is_teacher and self.is_on_duty

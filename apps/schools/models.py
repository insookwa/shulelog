from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class School(models.Model):
    """A tenant. Every scoped model in ShuleLog carries a FK to School."""

    class Subscription(models.TextChoices):
        TRIAL = "trial", "Trial"
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    # Short unique code printed on cards and used in card tokens, e.g. "SMK".
    code = models.CharField(max_length=10, unique=True)
    address = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=15, blank=True, help_text="256XXXXXXXXX")
    email = models.EmailField(blank=True)
    logo = models.ImageField(upload_to="school_logos/", blank=True)
    subscription_status = models.CharField(
        max_length=10, choices=Subscription.choices, default=Subscription.TRIAL
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        self.code = self.code.upper()
        super().save(*args, **kwargs)
        SchoolSettings.objects.get_or_create(school=self)

    @property
    def is_operational(self):
        return self.is_active and self.subscription_status != self.Subscription.SUSPENDED


class SchoolSettings(models.Model):
    """Per-school configuration (singleton per tenant)."""

    school = models.OneToOneField(School, on_delete=models.CASCADE, related_name="settings")

    # Gate SMS toggles — SMS costs money, schools choose what fires.
    sms_on_entry = models.BooleanField(default=True)
    sms_on_exit = models.BooleanField(default=True)
    entry_sms_template = models.CharField(
        max_length=160,
        default="ShuleLog: {name} entered {school} at {time}.",
    )
    exit_sms_template = models.CharField(
        max_length=160,
        default="ShuleLog: {name} left {school} at {time}.",
    )

    # Meal windows — the kitchen scan page auto-selects the meal from these.
    breakfast_start = models.TimeField(default="06:30")
    breakfast_end = models.TimeField(default="09:00")
    lunch_start = models.TimeField(default="12:00")
    lunch_end = models.TimeField(default="14:30")
    dinner_start = models.TimeField(default="18:00")
    dinner_end = models.TimeField(default="20:30")

    def __str__(self):
        return f"Settings — {self.school.name}"

    class Meta:
        verbose_name_plural = "School settings"


class Term(models.Model):
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name="terms")
    name = models.CharField(max_length=50)  # e.g. "Term 1"
    year = models.PositiveIntegerField(default=timezone.now().year)
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ["-year", "start_date"]
        unique_together = [("school", "name", "year")]

    def __str__(self):
        return f"{self.name} {self.year} — {self.school.code}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_current:
            Term.objects.filter(school=self.school, is_current=True).exclude(
                pk=self.pk
            ).update(is_current=False)

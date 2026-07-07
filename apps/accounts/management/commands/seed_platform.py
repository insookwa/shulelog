from django.core.management.base import BaseCommand

from apps.accounts.models import User
from apps.schools.models import School


class Command(BaseCommand):
    help = "Seed the platform: super admin + a demo school with a school admin."

    def handle(self, *args, **options):
        if not User.objects.filter(username="superadmin").exists():
            User.objects.create_superuser(
                username="superadmin",
                password="shulelog@2026",
                role=User.Roles.SUPER_ADMIN,
                must_change_password=True,
                first_name="Niktec",
                last_name="Admin",
            )
            self.stdout.write(self.style.SUCCESS("superadmin / shulelog@2026"))

        school, created = School.objects.get_or_create(
            code="DEMO", defaults={"name": "Demo High School"}
        )
        if created:
            self.stdout.write(self.style.SUCCESS("Demo High School (DEMO) created"))

        if not User.objects.filter(username="demoadmin").exists():
            User.objects.create_user(
                username="demoadmin",
                password="demo@2026",
                role=User.Roles.SCHOOL_ADMIN,
                school=school,
                must_change_password=True,
                first_name="Demo",
                last_name="Admin",
            )
            self.stdout.write(self.style.SUCCESS("demoadmin / demo@2026"))

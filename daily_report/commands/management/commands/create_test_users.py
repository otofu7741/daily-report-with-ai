from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

User = get_user_model()


class Command(BaseCommand):
    help = "Create a superuser and 3 test users for local/dev"

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Allow running in non-debug environment (use with care)",
        )
        parser.add_argument(
            "--recreate",
            action="store_true",
            help="If a user exists with the same username, delete and recreate it",
        )
        parser.add_argument(
            "--password",
            type=str,
            default="testpass",
            help="Password for test users",
        )

    def handle(self, *args, **options):
        if not settings.DEBUG and not options["force"]:
            self.stdout.write(
                self.style.ERROR("Refuse to run in non-debug environment (use --force)")
            )
            return

        created = []
        # 管理ユーザ
        admin_username = "admin"
        if User.objects.filter(username=admin_username).exists():
            if options["recreate"]:
                User.objects.filter(username=admin_username).delete()
                self.stdout.write(self.style.WARNING(f"Deleted existing user: {admin_username}"))
            else:
                self.stdout.write(self.style.NOTICE(f"Skipping existing user: {admin_username}"))
        if not User.objects.filter(username=admin_username).exists():
            User.objects.create_superuser(
                username=admin_username,
                email="admin@example.com",
                password=options["password"],
            )
            created.append(f"{admin_username} (superuser)")

        test_users = [
            ("alice", "alice@example.com"),
            ("bob", "bob@example.com"),
            ("carol", "carol@example.com"),
        ]
        for username, email in test_users:
            if User.objects.filter(username=username).exists():
                if options["recreate"]:
                    User.objects.filter(username=username).delete()
                    self.stdout.write(self.style.WARNING(f"Deleted existing user: {username}"))
                else:
                    self.stdout.write(self.style.NOTICE(f"Skipping existing user: {username}"))
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(
                    username=username, email=email, password=options["password"]
                )
                created.append(username)

        if created:
            self.stdout.write(self.style.SUCCESS("Created: " + ", ".join(created)))
        else:
            self.stdout.write("No users created (already exist).")

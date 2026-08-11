from django.core.management.base import BaseCommand
from apps.users.models import User


class Command(BaseCommand):
    help = 'Create a default admin user'

    def handle(self, *args, **options):
        if not User.objects.filter(email='admin@alumniconnect.com').exists():
            admin = User.objects.create_user(
                username='admin@alumniconnect.com',
                email='admin@alumniconnect.com',
                first_name='Admin',
                last_name='User',
                password='admin123',
                role='admin',
                is_staff=True,
                is_superuser=True,
                is_verified=True
            )
            self.stdout.write(self.style.SUCCESS(
                f'Admin user created successfully!\n'
                f'Email: admin@alumniconnect.com\n'
                f'Password: admin123'
            ))
        else:
            self.stdout.write(self.style.WARNING('Admin user already exists'))

from django.core.management.base import BaseCommand
from django.db import connections
import os
import urllib.request


class Command(BaseCommand):
    help = 'Check Django DB connection and Supabase endpoints'

    def handle(self, *args, **options):
        # Check Django DB
        try:
            with connections['default'].cursor() as cursor:
                cursor.execute('SELECT 1;')
                row = cursor.fetchone()
            self.stdout.write(self.style.SUCCESS(f"Django DB: OK (SELECT 1 returned {row[0]})"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Django DB: FAILED: {e}"))

        # Check Supabase env vars
        supabase_url = os.getenv('SUPABASE_URL')
        jwks_url = os.getenv('SUPABASE_JWKS_URL')
        supabase_key = os.getenv('SUPABASE_SECRET_KEY') or os.getenv('SUPABASE_PUBLISHABLE_KEY')

        if supabase_url:
            self.stdout.write(f"Supabase URL: {supabase_url}")
        else:
            self.stdout.write(self.style.WARNING('SUPABASE_URL not set'))

        # Try JWKS (public) endpoint if available
        if jwks_url:
            try:
                resp = urllib.request.urlopen(jwks_url, timeout=10)
                self.stdout.write(self.style.SUCCESS(f"Supabase JWKS reachable: HTTP {resp.getcode()}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Supabase JWKS unreachable: {e}"))
        else:
            self.stdout.write(self.style.WARNING('SUPABASE_JWKS_URL not set'))

        # Try REST API root if we have a key
        if supabase_url and supabase_key:
            rest_url = supabase_url.rstrip('/') + '/rest/v1/'
            req = urllib.request.Request(rest_url, headers={
                'apikey': supabase_key,
                'Authorization': f'Bearer {supabase_key}'
            })
            try:
                resp = urllib.request.urlopen(req, timeout=10)
                self.stdout.write(self.style.SUCCESS(f"Supabase REST reachable: HTTP {resp.getcode()}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Supabase REST unreachable: {e}"))
        else:
            self.stdout.write(self.style.WARNING('Supabase REST check skipped (missing URL or key)'))

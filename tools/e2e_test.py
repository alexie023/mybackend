import os
import sys
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
import django
# ensure project root is on sys.path so 'backend' package is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
django.setup()

from django.test import Client
from django.core.files.uploadedfile import SimpleUploadedFile
from django.conf import settings
import re
from api.models import User

c = Client()

email = 'e2e_test@example.com'
password = 'Passw0rd!'

# Prepare signup data
data = {
    'first_name': 'E2E',
    'last_name': 'Tester',
    'email': email,
    'password': password,
    'gender': 'Other',
}

# Prepare a small fake PNG file
png_bytes = b"\x89PNG\r\n\x1a\n" + b"fakepngcontent"
profile = SimpleUploadedFile('avatar.png', png_bytes, content_type='image/png')

print('-> POST /registration/signup/ (with file)')
# remove any existing user with this email to make the test idempotent
User.objects.filter(email=email).delete()
data_with_file = data.copy()
data_with_file['profile_picture'] = profile
resp = c.post('/registration/signup/', data_with_file, follow=True)
print('signup response status:', resp.status_code)

# Now login
print('-> POST /registration/login/')
resp = c.post('/registration/login/', {'email': email, 'password': password}, follow=True)
print('login response status:', resp.status_code)

# Fetch users list
print('-> GET /registration/users/')
resp = c.get('/registration/users/')
print('users response status:', resp.status_code)

content = resp.content.decode('utf-8', errors='replace')
print('users page length:', len(content))

found_name = 'E2E' in content or 'Tester' in content
print('found name on page?', found_name)

m = re.search(r'<img[^>]+src="([^"]+)"', content)
img_src = m.group(1) if m else None
print('first <img> src on page:', img_src)

if img_src and img_src.startswith(settings.MEDIA_URL):
    # Resolve to file path
    rel = img_src[len(settings.MEDIA_URL):]
    file_path = Path(settings.MEDIA_ROOT) / rel
    print('expected media file path:', file_path)
    print('file exists?', file_path.exists())
    if file_path.exists():
        print('file size:', file_path.stat().st_size)

print('\nE2E test completed')
sys.exit(0)

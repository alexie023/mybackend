import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','backend.settings')
import django
django.setup()
from api.models import User
from django.core.files.base import ContentFile

email='save_test@example.com'
User.objects.filter(email=email).delete()
user=User.objects.create(firstname='Save', lastname='Test', email=email, password='x', gender='Other')
content = b'\x89PNG\r\n\x1a\n' + b'contents'
user.profile_picture.save('save_test.png', ContentFile(content), save=True)
print('saved profile_picture name:', user.profile_picture.name)
from django.conf import settings
p = Path(settings.MEDIA_ROOT) / user.profile_picture.name
print('file exists:', p.exists(), 'size:', p.stat().st_size)

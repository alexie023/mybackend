import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','backend.settings')
import django
django.setup()
from api.models import User
from django.conf import settings

u = User.objects.order_by('-id').first()
print('Latest user:', u and u.email)
if not u:
    sys.exit(0)
print('profile_picture field repr:', repr(u.profile_picture))
print('profile_picture name:', getattr(u.profile_picture, 'name', None))
print('profile_picture url:', getattr(u.profile_picture, 'url', None))

media_root = Path(settings.MEDIA_ROOT)
profiles_dir = media_root / 'profiles'
print('MEDIA_ROOT:', media_root)
print('profiles dir exists?', profiles_dir.exists())
if profiles_dir.exists():
    files = list(profiles_dir.iterdir())
    print('profiles files:', [str(f) for f in files])
    for f in files:
        print(f, 'size', f.stat().st_size)

# Also check rendered template fragment for img tag
from django.template.loader import render_to_string
from django.template import Context
su = u
ctx = {'users':[su], 'current_user':'tester'}
html = render_to_string('registration/users_list.html', ctx)
print('\nRendered users_list snippet:')
start = html.find('<table')
print(html[start:start+800])

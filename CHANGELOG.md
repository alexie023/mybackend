# Changelog

## Unreleased

- chore: Bumped Django to 5.2.8 and asgiref to 3.11.0
- chore: Upgraded pip in virtualenv to 25.3
- feat: Added `dev-requirements.txt` with `black`, `isort`, `ruff`, `flake8`
- style: Ran `ruff --fix`, `isort`, and `black` across the codebase
- feat: Added homepage route in `backend/urls.py` serving `homepage.html`
- feat: Added `api/registration_urls.py` providing namespaced registration routes
- feat: Added lightweight template views in `api/views.py` for login/signup/users/create/update/delete/logout
  - Implemented password hashing (`make_password`) and verification (`check_password`) for form-based signup/login
  - Implemented simple session storage (`user_id`, `user_name`) for auth
- fix: Wrapped `User` model instances into `SimpleUser` objects in views so templates referencing `first_name`/`last_name` render without model changes
- feat: Updated `backend/settings.py` to include template directories and `STATICFILES_DIRS` and `MEDIA_ROOT` so templates and static/media files resolve

Notes:
- No migrations were required; model structure was left unchanged.
- Authentication is a lightweight, session-based approach using the existing `User` model. Consider migrating to Django's `AUTH_USER_MODEL` for full auth features.

How to commit locally

Run these commands in PowerShell from the project root:

```powershell
# stage all changes
git add -A
# create commit
git commit -m "chore: update deps, add dev tools, format code, add homepage and registration views, enable templates/static/media dirs, add basic session auth"
```

If `git` isn't installed, install it first (https://git-scm.com/downloads). If you want, I can try to initialize a repo and commit here — tell me to proceed and I will attempt it (may require `git` to be installed on this machine).

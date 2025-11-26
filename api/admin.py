from django.contrib import admin
from django.contrib.auth.hashers import make_password
from django.forms import CharField
from django.forms.widgets import PasswordInput

from .models import UserRegistration


class UserRegistrationAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'gender', 'date_registered')
    fields = ('first_name', 'last_name', 'email', 'password', 'gender', 'profile_picture', 'date_registered')
    readonly_fields = ('date_registered',)

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        # Make password field use a PasswordInput widget and allow it to be empty on edit
        if 'password' in form.base_fields:
            form.base_fields['password'].widget = PasswordInput(render_value=False)
            form.base_fields['password'].required = False
            form.base_fields['password'].help_text = "Leave blank to keep the current password"
        return form

    def save_model(self, request, obj, form, change):
        # Only hash password if it's been explicitly changed
        password = form.cleaned_data.get('password')
        if password:
            # User entered a new password, hash it
            obj.password = make_password(password)
        elif change:
            # Editing existing user without changing password, keep the old one
            # (Django will auto-reload the old value since we don't modify it)
            pass
        super().save_model(request, obj, form, change)


admin.site.register(UserRegistration, UserRegistrationAdmin)

# shop/decorators.py
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect

def admin_required(function):
    # This is a decorator that checks if a user is a staff member
    actual_decorator = user_passes_test(
        lambda u: u.is_active and u.is_staff,
        login_url='/', # Redirect to homepage if test fails
        redirect_field_name=None
    )
    return actual_decorator(function)
from django.contrib import messages
from django.contrib.auth import login, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render

from .forms import ForcePasswordChangeForm, LoginForm


class ShuleLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True


class ShuleLogoutView(LogoutView):
    pass


@login_required
def force_password_change(request):
    if request.method == "POST":
        form = ForcePasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Password updated. Welcome to ShuleLog.")
            return redirect("core:dashboard")
    else:
        form = ForcePasswordChangeForm(request.user)
    return render(request, "accounts/password_change.html", {"form": form})

from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from jobtrackapp.models import JobApplication

from .form import RegisterForm


def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            messages.success(
                request,
                "Account created successfully! Please log in."
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


class CustomLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True


@login_required
def dashboard_view(request):

    jobs = JobApplication.objects.filter(
        user=request.user
    )

    context = {
        'total_jobs': jobs.count(),

        'total_interviews': jobs.filter(
            status='Interview'
        ).count(),

        'total_selected': jobs.filter(
            status='Selected'
        ).count(),

        'total_rejected': jobs.filter(
            status='Rejected'
        ).count(),

        'recent_jobs': jobs[:5],
    }

    return render(
        request,
        'dashboard.html',
        context
    )


@login_required
def profile_view(request):
    return render(request, 'profile.html')



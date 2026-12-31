

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import JobApplication, Interview
from .forms import JobApplicationForm, InterviewForm


@login_required
def add_job(request):

    if request.method == 'POST':
        form = JobApplicationForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()

            messages.success(
                request,
                'Job application added successfully!'
            )

            return redirect('job_list')

    else:
        form = JobApplicationForm()

    return render(
        request,
        'add_job.html',
        {'form': form}
    )


@login_required
def job_list(request):

    jobs = JobApplication.objects.filter(
        user=request.user
    )

    search = request.GET.get('search', '').strip()
    status = request.GET.get('status', '')

    if search:
        jobs = jobs.filter(
            Q(company_name__icontains=search) |
            Q(job_role__icontains=search) |
            Q(location__icontains=search)
        )

    if status:
        jobs = jobs.filter(status=status)

    context = {
        'jobs': jobs,
        'search': search,
        'selected_status': status,
    }

    return render(
        request,
        'job_list.html',
        context
    )


@login_required
def edit_job(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = JobApplicationForm(
            request.POST,
            instance=job
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Application updated successfully!'
            )

            return redirect('job_list')

    else:
        form = JobApplicationForm(instance=job)

    return render(
        request,
        'edit_job.html',
        {'form': form}
    )


@login_required
def delete_job(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        job.delete()

        messages.success(
            request,
            'Application deleted successfully!'
        )

    return redirect('job_list')


@login_required
def add_interview(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = InterviewForm(request.POST)

        if form.is_valid():
            interview = form.save(commit=False)
            interview.application = job
            interview.save()

            messages.success(
                request,
                'Interview scheduled successfully!'
            )

            return redirect('job_list')

    else:
        form = InterviewForm()

    return render(
        request,
        'add_interview.html',
        {'form': form, 'job': job}
    )


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, InternshipRequestForm
from .models import InternshipRequest
from django.shortcuts import render, redirect, get_object_or_404
def register_view(request):

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = CustomUserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')


@login_required
def dashboard_view(request):

    user_role = request.user.role

    if user_role == 'STUDENT':
        dashboard_type = 'student'

    elif user_role == 'LECTURER':
        dashboard_type = 'lecturer'

    elif user_role == 'ADMIN':
        dashboard_type = 'admin'

    else:
        dashboard_type = 'unknown'

    return render(
        request,
        'accounts/dashboard.html',
        {'dashboard_type': dashboard_type}
    )

@login_required
def submit_internship_request(request):

    if request.user.role != 'STUDENT':
        return render(request, '403.html', status=403)

    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)

        if form.is_valid():
            internship = form.save(commit=False)
            internship.student = request.user
            internship.save()

            return redirect('my_requests')

    else:
        form = InternshipRequestForm()

    return render(
        request,
        'accounts/submit_request.html',
        {'form': form}
    )

@login_required
def my_requests_view(request):

    if request.user.role != 'STUDENT':
        return render(request, '403.html', status=403)

    requests = InternshipRequest.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(
        request,
        'accounts/my_requests.html',
        {'requests': requests}
    )

@login_required
def review_requests_view(request):

    if request.user.role != 'LECTURER':
        return render(request, '403.html', status=403)

    if request.method == 'POST':
        request_id = request.POST.get('request_id')
        action = request.POST.get('action')

        internship = get_object_or_404(
            InternshipRequest,
            id=request_id
        )

        if action in ['APPROVED', 'REJECTED']:
            internship.status = action
            internship.save()

        return redirect('review_requests')

    requests = InternshipRequest.objects.all().order_by('-created_at')

    return render(
        request,
        'accounts/review_requests.html',
        {'requests': requests}
    )

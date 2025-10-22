from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from my_app.models import HeartFailureTest, Notification
from .forms import HeartFailureTestForm
# Create your views here.
@login_required
def lab_dashboard(request):
    pending_tests = HeartFailureTest.objects.filter(status='pending')
    submitted_tests = HeartFailureTest.objects.filter(status='lab_test_available')

    notifications = Notification.objects.filter(recipient=request.user).order_by('-created_at')[:10]

    return render(request, 'lab_dashboard.html', {
        'pending_tests': pending_tests,
        'submitted_tests': submitted_tests,
        'notifications': notifications
    })
    
#Update lab test 
@login_required
def update_lab_test(request, test_id):
    test = get_object_or_404(HeartFailureTest, id=test_id)

    if request.method == 'POST':
        form = HeartFailureTestForm(request.POST, instance=test)
        if form.is_valid():
            updated_test = form.save(commit=False)
            updated_test.status = 'lab_test_available'
            updated_test.save()
            return redirect('lab_dash')
    else:
        form = HeartFailureTestForm(instance=test)

    return render(request, 'lab_test_form.html', {'form': form, 'test': test})    
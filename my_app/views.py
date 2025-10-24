from django.shortcuts import render,get_object_or_404, redirect
from .models import Notification, CustomUser, HeartFailureTest
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import HeartFailureTestForm
# Create your views here.

# Home page
def index(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        print(user)
        if user:
            login(request, user)

            if user.role == 'doctor':
                return redirect('doctor_dash')  # Replace with your actual URL name
            elif user.role == 'lab':
                return redirect('lab_dash')
            else:
                messages.warning(request, "Your role is not recognized.")
                return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('home')    
    return render(request, "index.html")
    

@login_required
def doctor_dashboard(request):
    doctor = request.user
    notifications = Notification.objects.filter(recipient=doctor).order_by('-created_at')[:10]
    tests = HeartFailureTest.objects.filter(doctor_in_charge=doctor).order_by('-created_at')

    if request.method == "POST":
        pass
    
    return render(request, 'doctor_dashboard.html', {
        'notifications': notifications,
        'tests': tests
    })

# mark notification as read
def mark_notification_read(request, notification_id):
    note = get_object_or_404(Notification, id=notification_id, recipient=request.user)
    note.is_read = True
    note.save()
    return redirect('doctor_dashboard')  # or wherever


# add test
def createTestView(request):
    form = HeartFailureTestForm()
    if request.method == "POST":
        form = HeartFailureTestForm(request.POST)
        if form.is_valid():
            test = form.save(commit=False)
            test.doctor_in_charge=request.user
            test.save()
            messages.success(request, "The test added successfully!")
            return redirect('doctor_dash')
        else:
            messages.error(request,'Something went wrong! Please try again!')
            return redirect('add-test')
    context = {
        'form':form
    }
    return render(request, "partials/add_test.html", context)
    
# Logout from the system
def logoutView(request):
    logout(request)
    return redirect('home')
from django.shortcuts import render

def dashboard_view(request):
    return render(request, 'learning/dashboard.html')

def subjects_view(request):
    return render(request, 'learning/subjects.html')

def topics_view(request):
    return render(request, 'learning/topics.html')

def resources_view(request):
    return render(request, 'learning/resources.html')
from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def axis(request):
    return render(request, 'index.html')

def landing_pages(request):
    return render(request, 'landing-page.html')

def the_pages(request):
    return render(request, 'the-observer.html')

def timer_pages(request):
    return render(request, 'timer.html')
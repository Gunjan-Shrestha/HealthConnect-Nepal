from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def doctors(request):
    return render(request, "doctors.html")
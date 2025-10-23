from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def teamB(request):
    return render(request, 'teamB.html')

def u19(request):
    return render(request, 'u19.html')

def u17(request):
    return render(request, 'u17.html')

def u15(request):
    return render(request, 'u15.html')

def u14(request):
    return render(request, 'u14.html')
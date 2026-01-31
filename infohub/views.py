from django.shortcuts import render

def mental_health(request):
    return render(request, 'infohub/mental_health.html')

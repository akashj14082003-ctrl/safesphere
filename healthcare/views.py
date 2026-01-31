from django.shortcuts import render
from .models import HealthcareResource

def resources(request):
    resources = HealthcareResource.objects.all()
    return render(request, 'healthcare/resources.html', {'resources': resources})

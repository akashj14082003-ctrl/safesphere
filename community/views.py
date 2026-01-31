from django.shortcuts import render, redirect
from .models import HelpPost
from django.contrib.auth.decorators import login_required

def help_list(request):
    posts = HelpPost.objects.order_by('-created_at')
    return render(request, 'community/help_list.html', {'posts': posts})


@login_required
def create_help(request):
    if request.method == 'POST':
        HelpPost.objects.create(
            user=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            location=request.POST['location'],
            is_help=request.POST.get('is_help') == 'need'
        )
        return redirect('help_list')
    return render(request, 'community/create_help.html')

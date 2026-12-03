from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Education, Skill, Project, ContactMessage

def home(request):
    if request.method == 'POST':
        naran = request.POST.get('naran')
        email = request.POST.get('email')
        mensajen = request.POST.get('mensajen')
        
        ContactMessage.objects.create(name=naran, email=email, message=mensajen)
        messages.success(request, 'Obrigadu! Ita-nia mensajen haruka ona.')
        return redirect('home')

    context = {
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
    }
    return render(request, 'index.html', context)
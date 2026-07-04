from datetime import date

from django.contrib import messages
from django.shortcuts import redirect, render

from .models import Contact


# Create your views here.
def index(request):
    context = {
        'variable': 'Rajdip is great'
    }
    return render(request, 'index.html', context)


def about(request):
    return render(request, 'about.html')


def services(request):
    return render(request, 'services.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        desc = request.POST.get('desc', '')

        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            desc=desc,
            date=date.today(),
        )
        messages.success(request, 'Your message was submitted successfully!')
        return redirect('contact')

    return render(request, 'contact.html')
# main/views.py
from django.shortcuts import render, redirect
from django.urls import reverse

from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import Portfolio, BoshSahifaQismi

from django.core.mail import send_mail
from django.conf import settings

def index(request):
    loyihalar = Portfolio.objects.all()
    bosh_sahifa = BoshSahifaQismi.objects.first()

    context = {
        'loyihalar': loyihalar,
        'bosh_sahifa': bosh_sahifa,
    }
    return render(request, 'index.html', context)


def about(request):
    return render(request, 'about.html')


def service(request):
    return render(request, 'services.html')


def prices(request):
    return render(request, 'prices.html')


# Yangi xizmatlar uchun funksiyalar qo'shildi
def diplom(request):
    return render(request, 'diplom.html')


def kurs(request):
    return render(request, 'kurs.html')


def slides(request):
    return render(request, 'slides.html')


def text_check(request):
    return render(request, 'text_check.html')


from django.shortcuts import render


def diplom(request):
    return render(request, 'diplom.html')


def guidelines(request):
    return render(request, 'guidelines.html')


def topics(request):
    return render(request, 'topics.html')


def kurs_ishi(request):
    return render(request, 'kurs_ishi.html')


def kurs_ishi_tartibi(request):
    return render(request, 'guideline.html')


def salyad_tayyorlash(request):
    return render(request, 'salyad_tayyorlash.html')


def salyad_maslahatlar(request):
    return render(request, 'salyad_maslahatlar.html')


def d(request):
    return render(request, 'd.html')


def k(request):
    return render(request, 'k.html')


def s(request):
    return render(request, 's.html')


def di_page(request):  # di.html
    return render(request, 'di.html')


def ku_page(request):  # ku.html
    return render(request, 'ku.html')


def sl_page(request):  # sl.html
    return render(request, 'sl.html')


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        subject = f"Yangi xabar: {name}"
        full_message = f"Ism: {name}\nEmail: {email}\n\nXabar:\n{message}"

        send_mail(
            subject,
            full_message,
            settings.DEFAULT_FROM_EMAIL,
            ['sening_emailing@gmail.com'],  # qabul qiluvchi email
            fail_silently=False,
        )

        return redirect('index')  # yuborilgandan keyin yana shu sahifaga qaytadi

    return render(request, "contact.html")

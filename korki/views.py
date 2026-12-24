from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .forms import RegistraciyaForm, LoginForm, ZayavkaForm, OtzivForm
from .models import Zayavka
# Create your views here.
def eto_admin(polzovatel):
    return polzovatel.is_authenticated and(polzovatel.is_superuser or polzovatel.username == 'Admin')

def registraciya_view(request):
    forma = RegistraciyaForm(request.POST or None)
    if forma.is_valid():
        login(request, forma.save())
        return redirect('my_kabinet')
    return render(request, 'registration/registraciya.html', {'forma': forma})

def login_view(request):
    forma = LoginForm(request, data=request.POST or None)
    if forma.is_valid():
      polzovatel = request.get_user()
      login(request, polzovatel)
      return redirect('adminka' if eto_admin(polzovatel) else 'my_kabinet')
    if request.method == 'POST':
        messages.error(request, 'Неверный логин или пароль!')
    return render(request, 'registration/login.html', {'forma': forma})

@login_required
def vyhod_view(request):
    logout(request)
    return redirect('login')

@login_required
def my_kabinet_view(request):
    zayavki = Zayavka.objects.filter(polzovatel=request.user)
    return redirect(request, 'my_kabinet.html', {'zayavki': zayavki})

@login_required
def sozdat_zayavky_view(request):
    forma = ZayavkaForm(request.POST or None)
    if forma.is_valid():
        zayavka = forma.save(commit=False)
        zayavka.polzovatel = request.user
        zayavka.save()
        messages.success(request, 'Ваша заявка отправлена!')
        return redirect('my_kabinet')
    return render(request, 'sozdat_zayavky.html', {'forma': forma })

@login_required
def dobavit_otziv_view(request, zayavka_id):
    zayavka = get_object_or_404(Zayavka, id=zayavka_id, polzovatel=request.user)
    forma = OtzivForm(request.POST or None)
    if forma.is_valid():
        otziv = forma.save(commit=False)
        otziv.polzovatel = request.user
        otziv.zayavka = zayavka
        otziv.save()
        messages.success(request, 'Ваш отзыв сохранён!')
        return redirect('my_kabinet')
    return render(request, 'dobavit_otziv.html', {'forma': forma, 'zayavka': zayavka})

@user_passes_test(eto_admin)
def adminka_view(request):
    if request.method == 'POST':
      zayavka = get_object_or_404(Zayavka, id=request.POST.get('zayavka_id'))
      zayavka.status = request.POST.get('status')
      zayavka.save()
      messages.success(request, 'Статус пользователя обновлён!')
      return redirect('adminka')
    return render(request, 'adminka.html', {'zayavki': Zayavka.objects.all(), 'spisok_statusov': Zayavka.STATUS})
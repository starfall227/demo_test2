from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .forms import RegistraciyaForm, LoginForm, ZayavkaForm, OtzivForm
from .models import Zayavka
# Create your views here.

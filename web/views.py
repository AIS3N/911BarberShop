# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.shortcuts import render
from .forms import *
import datetime
import time
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib.auth import authenticate, logout
from django.contrib.auth import login as auth_login
from django.shortcuts import redirect
from schedule.models import Calendar, Event, Occurrence

# Create your views here.


    ### Creation du premier schedule admin

#from schedule.models import Calendar, Event, Occurrence
#>>> import datetime
#>>> calendar = Calendar(name='admin', slug=datetime.datetime.now().strftime("%s"))
#>>> calendar.save()

    ###

def index(request):
    context = locals()
    template = 'index.html'
    return render(request, template, context)

def register(request):
    form2 = registerForm(request.POST or None)
    if form2.is_valid():
        try:
            user = User.objects.get(username=form2.cleaned_data["email"])
        except User.DoesNotExist:
            if form2.cleaned_data["password"] == form2.cleaned_data["password2"]:
                user = User.objects.create_user(form2.cleaned_data["email"], form2.cleaned_data["email"], form2.cleaned_data["password"])
                user.first_name = form2.cleaned_data["name"]
                user.last_name = form2.cleaned_data["surname"]
                user.save()
                slug_ = int(time.time())
                calendar = Calendar(name='planning', slug=str(slug_))
                calendar.save()
                calendar.create_relation(user)
                return redirect(index)
            else:
                error1 = True
        else:
            error2 = True
    context = locals()
    template = 'register.html'
    return render(request, template, context)

def login(request):
    form = connectionForm(request.POST or None)
    if form.is_valid():
        email = form.cleaned_data["email"]
        print form.cleaned_data["email"]
        password = form.cleaned_data["password"]
        user = authenticate(username=email, password=password)
        if user:
            auth_login(request, user)
            return redirect(index)
        else:
            error = True
    else:
        error = True

    context = locals()
    template = 'index.html'
    return render(request, template, context)

def logout2(request):
    logout(request)
    return redirect(index)

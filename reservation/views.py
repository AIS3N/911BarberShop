# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from schedule.settings import (
    CHECK_EVENT_PERM_FUNC, CHECK_OCCURRENCE_PERM_FUNC, EVENT_NAME_PLACEHOLDER,
    GET_EVENTS_FUNC, OCCURRENCE_CANCEL_REDIRECT, USE_FULLCALENDAR,
)
from django.shortcuts import render
from schedule.models import Calendar, Event, Occurrence
from .forms import *
from .models import *
from django.utils import timezone
import json, datetime, time
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponse
import sys

# Create your views here.


# User is Admin #

def user_is_admin(user):
    return user.is_superuser

def client(request):
    all_reserv = Event.objects.all()
    w = Event.objects.all().count()
    print "Count :"
    print w
    all_reserv_list = [[0 for x in range(2)] for y in range(w)]
    #datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    # for item in all_reserv:
    #     all_reserv_list.append('[moment("'+str(item.start)[:16]+'"), moment("'+str(item.end)[:16]+'")]')
    i = 0
    for item in all_reserv:
        all_reserv_list[i][0] = '"'+str(item.start)[:16]+'"'
        all_reserv_list[i][1] = '"'+str(item.end)[:16]+'"'
        i += 1

    for elem in all_reserv_list:
        print elem
    form3 = ReservationForm(request.POST or None)
    admin = User.objects.get(username="test5@test.com")
    calendar_admin = Calendar.objects.get_calendar_for_object(admin)
    all_events = Event.objects.filter(calendar_id=7)
    data_event = {}
    for item in all_events:
        data_event["hour"] = item.start.hour
    print data_event
    if form3.is_valid():
            user = request.user
            service = form3.cleaned_data['service']
            time_final = 0
            service_final = ""
            for item in service:
                data = json.loads(item)
                time_final = time_final + int(data["time"])
                service_final += " + "+data["service"]
            start_time = form3.cleaned_data['date']
            end_time = start_time + datetime.timedelta(minutes = int(time_final))
            calendar = Calendar.objects.get_calendar_for_object(user)
            user_name = user.first_name + " " + user.last_name
            day_event = Event.objects.filter(start__contains=datetime.date(start_time.year, start_time.month, start_time.day))
            avalaible = True
            for item in day_event:
                print item.start
                if start_time >= item.start and start_time < item.end:
                    avalaible = False
                elif end_time > item.start and end_time <= item.end:
                    avalaible = False
            if avalaible == True:
                data = {
                    'title' : user_name,
                    'description' : service_final[3:],
                    'start' : start_time,
                    'end' : end_time
                }

                #Récupération de l'heure, on soustrait 9 pour avoir la position sur les 12
                start_hour = start_time.hour - 9

                #On multiplie par 12 pour avoir la plage dans laquelle se trouve l'heure (9H = 1 à 12 / 18H = 108 à 120 etc)
                start_hour = start_hour * 12

                #On recupère la minute et on divise par 5 car dans chaque jour il y a 12 fois 5min
                start_minute = start_time.minute / 5

                #On additionne les 2 pour avoir la key (111 = 18H15 car 18H=108 et 15MIN/5 =3, 108 + 3 + 111)
                key1 = start_hour + start_minute

                #Même chose pour la date de fin
                end_hour = end_time.hour - 9
                end_hour = end_hour * 12
                end_minute = end_time.minute / 5
                key2 = end_hour + end_minute

                #On boucle de la date de début jusqu'a la date de fin et on stocke les key dans la bdd
                while (key1 < key2):
                    A = Available(key=key1)
                    A.save()
                    key1 += 1

                event = Event(**data)
                event_admin = Event(**data)
                event.save()
                event_admin.save()
                calendar_admin.events.add(event_admin)
                calendar.events.add(event)
                Timestamp(name = user_name, service = service_final[3:], start_time = time.mktime(start_time.timetuple()), end_time = time.mktime(end_time.timetuple())).save()
                #Event(start=start_time, end=end_time, creator_id=user.id, calendar_id=user.id, description=service_final[3:], title=service_final[3:]).save()
                #Reservation(name = user, service = service_final[3:], start_time = start_time, end_time = end_time).save()
    else:
        error_reservation = True
    all_reserv = Event.objects.all()
    context = locals()
    template = 'client_reservation.html'
    return render(request, template, context)

@user_passes_test(user_is_admin, login_url='/')
def admin_reservation(request):
    all_reserv = Event.objects.all()
    w = Event.objects.all().count()
    all_reserv_list = [[0 for x in range(2)] for y in range(w)]
    #datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    # for item in all_reserv:
    #     all_reserv_list.append('[moment("'+str(item.start)[:16]+'"), moment("'+str(item.end)[:16]+'")]')
    i = 0
    for item in all_reserv:
        all_reserv_list[i][0] = '"'+str(item.start)[:16]+'"'
        all_reserv_list[i][1] = '"'+str(item.end)[:16]+'"'
        i += 1

    form4 = AdminReservationForm(request.POST or None)
    if form4.is_valid():
            user_name = form4.cleaned_data['user_name']
            service = form4.cleaned_data['service']
            time_final = 0
            service_final = ""
            for item in service:
                data = json.loads(item)
                time_final = time_final + int(data["time"])
                service_final += " + "+data["service"]
            start_time = form4.cleaned_data['date']
            end_time = start_time + datetime.timedelta(minutes = int(time_final))
            calendar_admin = Calendar.objects.get_calendar_for_object(request.user)
            day_event = Event.objects.filter(start__contains=datetime.date(start_time.year, start_time.month, start_time.day))
            avalaible = True
            for item in day_event:
                print item.start
                if start_time >= item.start and start_time < item.end:
                    avalaible = False
                elif end_time > item.start and end_time <= item.end:
                    avalaible = False
            if avalaible == True:
                data = {
                    'title' : user_name,
                    'description' : service_final[3:],
                    'start' : start_time,
                    'end' : end_time
                }
                event = Event(**data)
                event.save()
                calendar_admin.events.add(event)
                Timestamp(name = user_name, service = service_final[3:], start_time = time.mktime(start_time.timetuple()), end_time = time.mktime(end_time.timetuple())).save()            #Event(start=start_time, end=end_time, creator_id=user.id, calendar_id=user.id, description=service_final[3:], title=service_final[3:]).save()
                #Reservation(name = user_name, service = service_final[3:], start_time = start_time, end_time = end_time).save()
    else:
        error_reservation = True
    context = locals()
    template = 'admin_reservation.html'
    return render(request, template, context)

def CheckIfAvailable(request):
    date = request.GET.get('date', None)
    date = int(date) / 1000.0
    reservation_list = Timestamp.objects.all()
    for reservation in reservation_list:
        print str(date) + " / " + str(reservation.start_time) + " / " + str(reservation.end_time)
        if float(date) - float(reservation.end_time) < 0 and float(date) - float(reservation.start_time) > 0:
            print 0
            return HttpResponse(0)
        else:
            print 1

    return HttpResponse(1)

from django import template
from web.forms import connectionForm
from django.shortcuts import render
from schedule.models import Calendar, Event, Occurrence

register = template.Library()
@register.simple_tag
def login_form():
    form = connectionForm()
    return form

@register.simple_tag
def get_calendar(user):
    calendar = Calendar.objects.get_calendar_for_object(user);
    if calendar == None:
        return None
    return calendar

from django.conf.urls import url

from . import views

urlpatterns = [
    url(r'client/$', views.client, name='client_reservation'),
    url(r'admin/$', views.admin_reservation, name='admin_reservation'),
    url(r'ajax/check_if_available/$', views.CheckIfAvailable, name='CheckIfAvailable'),
]

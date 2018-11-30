# -*- coding: utf-8 -*-
from django import forms
from bootstrap3_datetime.widgets import DateTimePicker

class ReservationForm(forms.Form):
        SERVICES_CHOICES = (
        ('{"service":"Coupe Shampoing", "time" : "40"}', 'Coupe Shampoing'),
        ('{"service":"Rasage du crane", "time" : "30"}', 'Rasage du crâne'),
        ('{"service":"Coupe enfant", "time" : "30"}', 'Coupe enfant (6 à 12ans)'),
        ('{"service":"Coupe", "time" : "30"}', 'Coupe'),
        ('{"service":"Taille Barbe tondeuse", "time" : "15"}', 'Taille Barbe tondeuse'),
        ('{"service":"Taille Barbe ciseaux", "time" : "30"}', 'Taille Barbe ciseaux'),
        ('{"service":"Contour de Barbe", "time" : "20"}', 'Contour de Barbe'),
        ('{"service":"Moustache", "time" : "10"}', 'Moustache'),
        ('{"service":"Rasage à l ancienne", "time" : "45"}', 'Rasage à l\'ancienne'),
        ('{"service":"Soin X-Tenso", "time" : "60"}', 'Soin X-Tenso'),
        ('{"service":"Cover Barbe", "time" : "15"}', 'Cover Barbe'),
        ('{"service":"Cover cheveux", "time" : "30"}', 'Cover cheveux'),
        ('{"service":"Soins Capillaire", "time" : "45"}', 'Soins Capillaire'),
        ('{"service":"Lissage brésilien", "time" : "60"}', 'Lissage brésilien'),
        ('{"service":"Defrisage", "time" : "30"}', 'Defrisage'),
        ('{"service":"Les couleurs", "time" : "60"}', 'Les couleurs'),
        ('{"service":"Les meches", "time" : "60"}', 'Les mêches'),
        )
        service = forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple(), choices = SERVICES_CHOICES, required=True, label = 'Service')
        date = forms.DateTimeField(widget=forms.TextInput(attrs={'class' : 'form-control'}))

class   AdminReservationForm(forms.Form):
        SERVICES_CHOICES = (
        ('{"service":"Coupe Shampoing", "time" : "40"}', 'Coupe Shampoing'),
        ('{"service":"Rasage du crane", "time" : "30"}', 'Rasage du crâne'),
        ('{"service":"Coupe enfant", "time" : "30"}', 'Coupe enfant (6 à 12ans)'),
        ('{"service":"Coupe", "time" : "30"}', 'Coupe'),
        ('{"service":"Taille Barbe tondeuse", "time" : "15"}', 'Taille Barbe tondeuse'),
        ('{"service":"Taille Barbe ciseaux", "time" : "30"}', 'Taille Barbe ciseaux'),
        ('{"service":"Contour de Barbe", "time" : "20"}', 'Contour de Barbe'),
        ('{"service":"Moustache", "time" : "10"}', 'Moustache'),
        ('{"service":"Rasage à l ancienne", "time" : "45"}', 'Rasage à l\'ancienne'),
        ('{"service":"Soin X-Tenso", "time" : "60"}', 'Soin X-Tenso'),
        ('{"service":"Cover Barbe", "time" : "15"}', 'Cover Barbe'),
        ('{"service":"Cover cheveux", "time" : "30"}', 'Cover cheveux'),
        ('{"service":"Soins Capillaire", "time" : "45"}', 'Soins Capillaire'),
        ('{"service":"Lissage brésilien", "time" : "60"}', 'Lissage brésilien'),
        ('{"service":"Defrisage", "time" : "30"}', 'Defrisage'),
        ('{"service":"Les couleurs", "time" : "60"}', 'Les couleurs'),
        ('{"service":"Les meches", "time" : "60"}', 'Les mêches'),
        )
    	user_name = forms.CharField(required=True, label="Nom", max_length=100, widget=forms.TextInput(attrs={'class' : 'form-control', 'placeholder' : "Entrez le nom du client"}))
        service = forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple(), choices = SERVICES_CHOICES, required=True, label = 'Service')
        date = forms.DateTimeField(widget=forms.TextInput(attrs={'class' : 'form-control'}))

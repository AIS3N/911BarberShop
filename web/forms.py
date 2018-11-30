# -*- coding: utf-8 -*-
from django import forms

class connectionForm(forms.Form):
	email = forms.EmailField(required=True, label="", max_length=100, widget=forms.TextInput(attrs={'class' : 'form-control', 'placeholder' : 'Email address', 'id' : 'exampleInputEmail2'}))
	password = forms.CharField(required=True, label="", max_length=100, widget=forms.PasswordInput(attrs={'class' : 'form-control', 'placeholder' : 'Password', 'id' : 'exampleInputPassword2'}))

class registerForm(forms.Form):
	email = forms.EmailField(required=True, label="Email", widget=forms.TextInput(attrs={'class' : 'form-control', 'placeholder' : 'Entrez votre email'}))
	name = forms.CharField(required=True, label="Prénom", max_length=100, widget=forms.TextInput(attrs={'class' : 'form-control', 'placeholder' : "Entrez votre prenom"}))
	surname = forms.CharField(required=True, label="Nom", widget=forms.TextInput(attrs={'class' : 'form-control', 'placeholder' : 'Entrez votre nom'}))
	password = forms.CharField(required=False, label="Mot de passe", max_length=100, widget=forms.PasswordInput(attrs={'class' : 'form-control', 'placeholder' : 'Entrez votre mot de passe'}))
	password2 = forms.CharField(required=False, label="Confirmez le mot de passe", max_length=100, widget=forms.PasswordInput(attrs={'class' : 'form-control', 'placeholder' : 'Confirmez le mot de passe'}))

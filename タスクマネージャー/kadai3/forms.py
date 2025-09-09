from django import forms
from .models import Member
from django.db import models

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'email', 'age', 'birthday']

class FindForm(forms.Form):
    name = forms.CharField(label='名前', required=False)


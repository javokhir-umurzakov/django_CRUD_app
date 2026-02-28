from django import forms
from .models import Employee
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['full_name', 'email', 'phone', 'position', 'salary']
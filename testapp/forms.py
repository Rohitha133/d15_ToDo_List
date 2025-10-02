from django import forms
from testapp.models import ToDo

class ToDoForm(forms.ModelForm):
    class Meta:
        model=ToDo
        fields='__all__'
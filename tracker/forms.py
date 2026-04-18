from django import forms
from .models import Workout

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['activity', 'duration', 'date']  #specify the fields we want to include in the form from the workout model
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})  #use a date picker for the date field in the form
        }


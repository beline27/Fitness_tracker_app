from django.db import models

# Create your models here.

class Workout(models.Model):
    activity = models.CharField(max_length=200) #save space for activity name with length of 200 characters
    duration = models.IntegerField(help_text="Duration in minutes") #save duration of workout in minutes as an integer
    date = models.DateField() #save date of workout as a date field

    def __str__(self):
        return f'{self.activity} for {self.duration} minutes on {self.date}'  #returns : run for 30 minutes on 2024-06-01 when we print the workout object
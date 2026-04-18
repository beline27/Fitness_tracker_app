from django.contrib import admin
from .models import Workout

# Register your models here.
admin.site.register(Workout)   #add workout model to the admin site so we can manage it through the admin interface

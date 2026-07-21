from django.urls import path
from . import views

urlpatterns = [
    path('', views.workout_list, name='workout_list'),  #URL pattern for the workout list view, which will be the homepage of the app
    path('add/', views.add_workout, name='add_workout'),  #URL pattern for the add workout view, which will display the form to add a new workout
]


from django.shortcuts import redirect, render
from .models import Workout
from .forms import WorkoutForm

# Create your views here.
def workout_list(request):
    workouts = Workout.objects.all().order_by('date')  #get all workout objects from the database
    return render(request, 'tracker/workout_list.html', {'workouts': workouts})  #render the workout list template with the workouts context

def add_workout(request):
    if request.method == 'POST':  #check if the form is submitted
        form = WorkoutForm(request.POST)  #create a form instance with the submitted data
        if form.is_valid():  #validate the form data
            form.save()  #save the new workout to the database
            return redirect('workout_list')  #redirect to the workout list view after saving
    else:
        form = WorkoutForm()  #Method is GET, so it creates an empty form instance to display to the user
    return render(request, 'tracker/add_workout.html', {'form': form})  #render the add workout template with the form context



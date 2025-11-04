from django.shortcuts import render
from .models import Profile, LearningEntry

# View for the main learning journey page
def index(request):
    entries = LearningEntry.objects.all().order_by('-date')  # get all entries
    return render(request, 'spJourney/index.html', {'entries': entries})

# View for about me page
def about_me(request):
    profile = Profile.objects.first()  # assuming you have one profile
    return render(request, 'spJourney/aboutMe.html', {'profile': profile})



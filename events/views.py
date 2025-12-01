from django.shortcuts import render
from .models import Event
from django.utils import timezone

def events_list(request):
    events = Event.objects.filter(is_active=True).order_by('date')
    context = {'events': events}
    return render(request, 'events/events.html', context)

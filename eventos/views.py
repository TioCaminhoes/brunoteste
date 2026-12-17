from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from eventos.forms import EventoForm
from eventos.models import Evento
from django.utils import timezone

class EventListView(ListView):
    model = Evento
    template_name = 'events/index.html'
    context_object_name = 'events'
    ordering = ['date']

    def get_queryset(self):
        return Evento.objects.filter(date__gte=timezone.now().date()).order_by('date')

class DetailEventView(DetailView):
    model = Evento
    template_name = 'events/detail.html'
    context_object_name = 'events'

class CreateEventView(CreateView):
    model = Evento
    template_name = 'events/create.html'
    form_class = EventoForm

    def get_success_url(self):
        return reverse_lazy('event_detail', kwargs={'pk': self.object.pk})


class DeleteEventView(DeleteView):
    model = Evento
    template_name = 'events/delete.html'
    success_url = reverse_lazy('event_list')
    context_object_name = 'events'
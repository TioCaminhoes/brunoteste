from django.shortcuts import render, redirect
from django.db import transaction
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from eventos.forms import EventoForm, TicketFormSet
from eventos.models import Evento
from django.utils import timezone
from django.contrib.auth.mixins import LoginRequiredMixin

class AuthorRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.autor != self.request.user:
            return redirect('event_list')
        return super().dispatch(request, *args, **kwargs)

class TicketFormSetMixin:
    def get_formset(self):
        instance = getattr(self, 'object', None)
        if self.request.method == 'POST':
            return TicketFormSet(self.request.POST, self.request.FILES, instance=instance)
        return TicketFormSet(instance=instance)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ticket_formset'] = self.get_formset()
        return context

    def form_valid(self, form):
        ticket_formset = self.get_formset()
        
        if ticket_formset.is_valid():
            with transaction.atomic():
                self.object = form.save()
                ticket_formset.instance = self.object
                ticket_formset.save()

            return redirect(self.get_success_url())
        return self.form_invalid(form)


class EventListView(ListView):
    model = Evento
    template_name = 'events/index.html'
    context_object_name = 'events'
    ordering = ['date']

    def get_queryset(self):
        return Evento.objects.filter(date__gte=timezone.now().date()).order_by('date')

class DetailEventView(LoginRequiredMixin, DetailView):
    model = Evento
    template_name = 'events/detail.html'
    context_object_name = 'events'

class CreateEventView(LoginRequiredMixin, TicketFormSetMixin, CreateView):
    model = Evento
    template_name = 'events/create.html'
    form_class = EventoForm

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('event_detail', kwargs={'pk': self.object.pk})




class DeleteEventView(AuthorRequiredMixin, LoginRequiredMixin, TicketFormSetMixin, DeleteView):
    model = Evento
    template_name = 'events/delete.html'
    success_url = reverse_lazy('event_list')
    context_object_name = 'events'




class UpdateEventView(AuthorRequiredMixin, LoginRequiredMixin, TicketFormSetMixin, UpdateView):
    model = Evento
    template_name = 'events/update.html'
    form_class = EventoForm

    def get_success_url(self):
        return reverse_lazy('event_detail', kwargs={'pk': self.object.pk})
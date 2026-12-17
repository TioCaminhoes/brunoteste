from django import forms
from .models import Evento, Ticket
from django.forms import inlineformset_factory

class EventoForm(forms.ModelForm):

    class Meta:
        model = Evento
        fields = ['title', 'date', 'capacity', 'is_online', 'link', 'banner']
        labels = {
            'title': 'Título',
            'date': 'Data',
            'capacity': 'Capacidade',
            'is_online': 'Online',
            'link': 'Link',
            'banner': 'Banner',
        }
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'capacity': forms.NumberInput(attrs={'min': 1, 'max': 500}),
            'link': forms.URLInput(attrs={'placeholder': 'https://exemplo.com'}),
            'is_online': forms.CheckboxInput(),
            'title': forms.TextInput(attrs={'placeholder': 'Digite o título do evento'}),
            'banner': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        is_online = cleaned_data.get('is_online')
        link = cleaned_data.get('link')

        if is_online and not link:
            self.add_error('link', 'O link é obrigatório para eventos online.')

    def clean_title(self):
        title = self.cleaned_data.get('title')
        title = title.strip()
        return title

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['name', 'price']
        labels = {
            'name': 'Nome do Ingresso',
            'price': 'Preço',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Digite o nome do ingresso'}),
            'price': forms.NumberInput(attrs={'min': 0, 'step': 0.01}),
        }

TicketFormSet = inlineformset_factory(
    Evento, 
    Ticket, 
    fields=('name', 'price'), 
    extra=1, 
    can_delete=True,
    validate_min=True,
    min_num=1,
)
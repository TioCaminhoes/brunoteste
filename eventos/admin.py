from django.contrib import admin

from eventos.forms import EventoForm
from eventos.models import Evento

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'capacity', 'is_online', 'link')
    list_filter = ('is_online',)
    search_fields = ('title',)
    form = EventoForm

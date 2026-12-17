from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):
    if value < timezone.now().date():
        raise ValidationError("não pode ser uma data passada.")

def validate_file_size(value):
    limit = 2 * 1024 * 1024 
    if value.size > limit:
        raise ValidationError('O tamanho do arquivo não pode exceder 2 MB.')
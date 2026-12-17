from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator, FileExtensionValidator, MinValueValidator, MaxValueValidator
from .validators import validate_future_date, validate_file_size

class Evento(models.Model):
    title = models.CharField(max_length=100, validators=[MinLengthValidator(5)])
    date = models.DateField(validators=[validate_future_date])
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField("online", default=False)
    link = models.URLField(blank=True, null=True)
    banner = models.ImageField(upload_to='event_banners/', validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png']), validate_file_size], blank=True, null=True)
    autor = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='eventos')

    def __str__(self):
        return self.title

class Ticket(models.Model):
    event = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='tickets')
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])

    def __str__(self):
        return f"{self.name} - {self.event.title}"
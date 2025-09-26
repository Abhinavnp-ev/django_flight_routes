from django.db import models

# Create your models here.


from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError

class Airport(models.Model):
    """
    Model representing an Airport with unique airport code
    """
    code = models.CharField(
        max_length=10, 
        unique=True, 
        help_text="Airport code (e.g., LAX, JFK)"
    )
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['code']
        verbose_name = "Airport"
        verbose_name_plural = "Airports"

    def __str__(self):
        return f"{self.code} - {self.name}"


class AirportRoute(models.Model):
    """
    Model representing a route between airports with position and duration
    Position represents the sequence/order in a multi-stop route
    Duration is in minutes
    """
    POSITION_CHOICES = [
        (1, '1st Position'),
        (2, '2nd Position'),
        (3, '3rd Position'),
        (4, '4th Position'),
        (5, '5th Position'),
        (6, '6th Position'),
        (7, '7th Position'),
        (8, '8th Position'),
        (9, '9th Position'),
        (10, '10th Position'),
    ]

    airport_code = models.ForeignKey(
        Airport, 
        on_delete=models.CASCADE,
        related_name='routes',
        help_text="Select the airport for this route segment"
    )
    position = models.PositiveIntegerField(
        choices=POSITION_CHOICES,
        validators=[MinValueValidator(1)],
        help_text="Position/sequence in the route (1-10)"
    )
    duration = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        help_text="Duration in minutes"
    )
    route_name = models.CharField(
        max_length=100, 
        help_text="Name/identifier for this route"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['route_name', 'position']
        verbose_name = "Airport Route"
        verbose_name_plural = "Airport Routes"
        # Ensure unique combination of route_name and position
        unique_together = ['route_name', 'position']

    def clean(self):
        """Custom validation"""
        if self.position < 1 or self.position > 10:
            raise ValidationError("Position must be between 1 and 10")
        if self.duration < 1:
            raise ValidationError("Duration must be at least 1 minute")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.route_name} - Position {self.position}: {self.airport_code.code} ({self.duration} min)"
    
    
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class Movie(models.Model):
    """Model representing a movie"""
    title = models.CharField(max_length=255)
    duration_minutes = models.PositiveIntegerField()
    
    def __str__(self):
        return self.title


class Show(models.Model):
    """Model representing a movie show"""
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='shows')
    screen_name = models.CharField(max_length=50)
    date_time = models.DateTimeField()
    total_seats = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.movie.title} - {self.screen_name} - {self.date_time}"
    
    def available_seats(self):
        """Returns the number of available seats for this show"""
        booked_seats = Booking.objects.filter(show=self, status='booked').count()
        return self.total_seats - booked_seats
    
    def is_seat_available(self, seat_number):
        """Check if a specific seat is available"""
        if seat_number < 1 or seat_number > self.total_seats:
            return False
        return not Booking.objects.filter(show=self, seat_number=seat_number, status='booked').exists()


class Booking(models.Model):
    """Model representing a seat booking"""
    STATUS_CHOICES = (
        ('booked', 'Booked'),
        ('cancelled', 'Cancelled'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='bookings')
    seat_number = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='booked')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['show', 'seat_number']
    
    def __str__(self):
        return f"{self.user.username} - {self.show} - Seat {self.seat_number}"
    
    def clean(self):
        """Validate booking constraints"""
        # Check if seat number is valid
        if self.seat_number < 1 or self.seat_number > self.show.total_seats:
            raise ValidationError(f"Invalid seat number. Must be between 1 and {self.show.total_seats}")
        
        # Check if seat is already booked (only for new bookings)
        if not self.pk and Booking.objects.filter(show=self.show, seat_number=self.seat_number, status='booked').exists():
            raise ValidationError("This seat is already booked.")
    
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

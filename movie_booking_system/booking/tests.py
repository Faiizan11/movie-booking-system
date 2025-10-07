from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from datetime import datetime, timedelta
from .models import Movie, Show, Booking


class BookingTests(TestCase):
    def setUp(self):
        # Create test users
        self.user1 = User.objects.create_user(username='testuser1', password='password123')
        self.user2 = User.objects.create_user(username='testuser2', password='password123')
        
        # Create test movie
        self.movie = Movie.objects.create(title='Test Movie', duration_minutes=120)
        
        # Create test show
        self.show = Show.objects.create(
            movie=self.movie,
            screen_name='Screen 1',
            date_time=datetime.now() + timedelta(days=1),
            total_seats=50
        )
        
        # Create a test booking
        self.booking = Booking.objects.create(
            user=self.user1,
            show=self.show,
            seat_number=10,
            status='booked'
        )
        
        # Setup API client
        self.client = APIClient()
    
    def test_book_seat_success(self):
        # Login as user2
        self.client.force_authenticate(user=self.user2)
        
        # Book a seat
        url = reverse('book-seat', kwargs={'show_id': self.show.id})
        data = {'seat_number': 20}
        response = self.client.post(url, data, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['seat_number'], 20)
        self.assertEqual(response.data['status'], 'booked')
        
        # Verify booking was created in database
        self.assertTrue(Booking.objects.filter(user=self.user2, show=self.show, seat_number=20).exists())
    
    def test_book_seat_already_booked(self):
        # Login as user2
        self.client.force_authenticate(user=self.user2)
        
        # Try to book an already booked seat
        url = reverse('book-seat', kwargs={'show_id': self.show.id})
        data = {'seat_number': 10}  # This seat is already booked by user1
        response = self.client.post(url, data, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_book_seat_invalid_number(self):
        # Login as user2
        self.client.force_authenticate(user=self.user2)
        
        # Try to book an invalid seat number
        url = reverse('book-seat', kwargs={'show_id': self.show.id})
        data = {'seat_number': 100}  # Seat number exceeds total seats
        response = self.client.post(url, data, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_cancel_booking_success(self):
        # Login as user1
        self.client.force_authenticate(user=self.user1)
        
        # Cancel the booking
        url = reverse('cancel-booking', kwargs={'booking_id': self.booking.id})
        response = self.client.put(url, {}, format='json')
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'cancelled')
        
        # Verify booking was updated in database
        updated_booking = Booking.objects.get(id=self.booking.id)
        self.assertEqual(updated_booking.status, 'cancelled')
    
    def test_cancel_other_user_booking(self):
        # Login as user2
        self.client.force_authenticate(user=self.user2)
        
        # Try to cancel user1's booking
        url = reverse('cancel-booking', kwargs={'booking_id': self.booking.id})
        response = self.client.put(url, {}, format='json')
        
        # Check response - should be not found since user2 doesn't own this booking
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        
        # Verify booking was not updated in database
        updated_booking = Booking.objects.get(id=self.booking.id)
        self.assertEqual(updated_booking.status, 'booked')
    
    def test_my_bookings(self):
        # Create another booking for user1
        Booking.objects.create(
            user=self.user1,
            show=self.show,
            seat_number=11,
            status='booked'
        )
        
        # Login as user1
        self.client.force_authenticate(user=self.user1)
        
        # Get my bookings
        url = reverse('user-bookings')
        response = self.client.get(url)
        
        # Check response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)  # User1 should have 2 bookings

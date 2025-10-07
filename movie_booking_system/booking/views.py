from django.db import transaction
from django.shortcuts import redirect
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.models import User
from .models import Movie, Show, Booking
from .serializers import (
    UserSerializer, MovieSerializer, ShowSerializer,
    BookingSerializer, BookingCancellationSerializer
)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def api_root(request):
    """Redirect to API documentation"""
    return redirect('/swagger/')


class SignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [permissions.AllowAny]


class ShowListView(generics.ListAPIView):
    serializer_class = ShowSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        movie_id = self.kwargs['movie_id']
        return Show.objects.filter(movie_id=movie_id)


class BookSeatView(generics.CreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        show_id = self.kwargs['show_id']
        try:
            show = Show.objects.get(id=show_id)
        except Show.DoesNotExist:
            return Response({"error": "Show not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # Add show to request data
        data = request.data.copy()
        data['show'] = show_id
        
        # Create a serializer with the modified data
        serializer = self.get_serializer(data=data)
        
        # Validate and save with retry logic for concurrent booking attempts
        max_retries = 3
        for attempt in range(max_retries):
            try:
                if serializer.is_valid(raise_exception=True):
                    booking = serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                if attempt == max_retries - 1:  # Last attempt
                    return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({"error": "Failed to book seat after multiple attempts"}, 
                        status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CancelBookingView(generics.UpdateAPIView):
    serializer_class = BookingCancellationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # Only allow users to cancel their own bookings
        return Booking.objects.filter(user=self.request.user)
    
    def update(self, request, *args, **kwargs):
        booking_id = self.kwargs['booking_id']
        try:
            booking = Booking.objects.get(id=booking_id, user=request.user)
        except Booking.DoesNotExist:
            return Response({"error": "Booking not found or not owned by you"}, 
                            status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(booking, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response(serializer.data)


class UserBookingsView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # Return all bookings for the current user
        return Booking.objects.filter(user=self.request.user).order_by('-created_at')

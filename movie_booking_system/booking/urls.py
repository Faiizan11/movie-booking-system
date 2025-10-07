from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    api_root, SignupView, MovieListView, ShowListView,
    BookSeatView, CancelBookingView, UserBookingsView
)

urlpatterns = [
    # API root
    path('', api_root, name='api-root'),
    
    # Authentication endpoints
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Movie and Show endpoints
    path('movies/', MovieListView.as_view(), name='movie-list'),
    path('movies/<int:movie_id>/shows/', ShowListView.as_view(), name='show-list'),
    
    # Booking endpoints
    path('shows/<int:show_id>/book/', BookSeatView.as_view(), name='book-seat'),
    path('bookings/<int:booking_id>/cancel/', CancelBookingView.as_view(), name='cancel-booking'),
    path('my-bookings/', UserBookingsView.as_view(), name='user-bookings'),
]
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Movie, Show, Booking


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'duration_minutes']


class ShowSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(source='movie.title', read_only=True)
    available_seats = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Show
        fields = ['id', 'movie', 'movie_title', 'screen_name', 'date_time', 'total_seats', 'available_seats']
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['available_seats'] = instance.available_seats()
        return representation


class BookingSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    show_details = ShowSerializer(source='show', read_only=True)
    
    class Meta:
        model = Booking
        fields = ['id', 'user', 'show', 'show_details', 'seat_number', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']
    
    def validate(self, data):
        # Check if seat number is valid
        show = data['show']
        seat_number = data['seat_number']
        
        if seat_number < 1 or seat_number > show.total_seats:
            raise serializers.ValidationError(f"Invalid seat number. Must be between 1 and {show.total_seats}")
        
        # Check if seat is already booked
        if Booking.objects.filter(show=show, seat_number=seat_number, status='booked').exists():
            raise serializers.ValidationError("This seat is already booked.")
        
        return data


class BookingCancellationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'status']
        read_only_fields = ['id']
    
    def validate(self, data):
        # Ensure the booking belongs to the current user
        if self.instance.user != self.context['request'].user:
            raise serializers.ValidationError("You cannot cancel someone else's booking.")
        
        # Ensure the booking is not already cancelled
        if self.instance.status == 'cancelled':
            raise serializers.ValidationError("This booking is already cancelled.")
        
        return data
    
    def update(self, instance, validated_data):
        instance.status = 'cancelled'
        instance.save()
        return instance
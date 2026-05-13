from rest_framework import serializers

from .models import Property, Reservation
from useraccount.serializers import UserDetailSerializer


class PropertySerializer(serializers.ModelSerializer):

  class Meta:
    model = Property
    fields = [
        'id', 'title', 'description', 'price_per_night', 'bedrooms',
        'bathrooms', 'guests', 'country', 'country_code', 'category', 'image',
        'image_url', 'landlord', 'created_at', 'updated_at'
    ]
    read_only_fields = ['id', 'landlord', 'created_at', 'updated_at']


class PropertiesDetailSerializer(serializers.ModelSerializer):
  landlord = UserDetailSerializer(read_only=True, many=False)

  class Meta:
    model = Property
    fields = [
        'id',
        'title',
        'description',
        'price_per_night',
        'image_url',
        'bedrooms',
        'bathrooms',
        'guests',
        'landlord',
    ]
    read_only_fields = ['id', 'landlord']


class ReservationsListSerializer(serializers.ModelSerializer):
  property = PropertySerializer(read_only=True, many=False)

  class Meta:
    model = Reservation
    fields = [
        'id', 'property', 'start_date', 'end_date', 'number_of_nights',
        'total_price', 'guests'
    ]
    read_only_fields = ['id', 'property']

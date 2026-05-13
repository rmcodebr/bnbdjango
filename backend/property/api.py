from django.http import JsonResponse
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Property, Reservation
from .serializers import PropertySerializer, PropertiesDetailSerializer, ReservationsListSerializer
from useraccount.models import User
from rest_framework_simplejwt.tokens import AccessToken


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def properties_list(request):

  try:
    token = request.META["HTTP_AUTHORIZATION"].split('Bearer ')[1]
    token = AccessToken(token)
    user_id = token.payload['user_id']
    user = User.objects.get(pk=user_id)
  except Exception as e:
    user = None
  # print('USERRRR: ', user)

  favorites = []
  properties = Property.objects.all()

  # Filter
  is_favorites = request.GET.get('is_favorites', '')
  landlord_id = request.GET.get('landlord_id', '')

  country = request.GET.get('country', '')
  category = request.GET.get('category', '')
  checkin_date = request.GET.get('checkIn', '')
  checkout_date = request.GET.get('checkOut', '')
  bedrooms = request.GET.get('numBedrooms', '')
  guests = request.GET.get('numGuests', '')
  bathrooms = request.GET.get('numBathrooms', '')

  if checkin_date and checkout_date:
    exact_matches = Reservation.objects.filter(
        start_date=checkout_date) | Reservation.objects.filter(
            end_date=checkout_date)
    overlap_matches = Reservation.objects.filter(start_date_lte=checkout_date,
                                                 end_date__gte=checkin_date)
    all_matches = []

    for reservation in exact_matches | overlap_matches:
      all_matches.append(reservation.property_id)

    properties = properties.exclude(id__in=all_matches)

  if landlord_id:
    properties = properties.filter(landlord_id=landlord_id)

  if is_favorites:
    properties = properties.filter(favorited__in=[user])

  if guests:
    properties = properties.filter(guests__gte=guests)

  if bedrooms:
    properties = properties.filter(bedrooms__gte=bedrooms)

  if bathrooms:
    properties = properties.filter(bathrooms__gte=bathrooms)

  if country:
    properties = properties.filter(country=country)

  if category and category != 'undefined':
    properties = properties.filter(category=category)

  # Favorites

  if user:
    for property in properties:
      if user in property.favorited.all():
        favorites.append(property.id)

  # print('FAVORITESS: ', favorites)

  serializer = PropertySerializer(properties, many=True)
  return JsonResponse({
      'data': serializer.data,
      'favorites': favorites
  },
                      safe=False)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_property(request):
  # 1. No DRF, request.data já contém textos e arquivos (FILES)
  serializer = PropertySerializer(data=request.data)

  if serializer.is_valid():
    serializer.save(landlord=request.user)

    return Response(
        {
            'success': True,
            'message': 'Property created successfully'
        },
        status=status.HTTP_201_CREATED)

  else:
    print('Erro de validação:', serializer.errors)
    return Response(
        {
            'success': False,
            'message': 'Invalid data',
            'errors': serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
def properties_detail(request, pk):
  try:
    property = Property.objects.get(pk=pk)
  except Property.DoesNotExist:
    return Response({
        'success': False,
        'message': 'Property not found'
    },
                    status=status.HTTP_404_NOT_FOUND)

  serializer = PropertiesDetailSerializer(property, many=False)
  return JsonResponse(serializer.data, safe=False)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def book_property(request, pk):
  try:
    property = Property.objects.get(pk=pk)
  except Property.DoesNotExist:
    return Response({
        'success': False,
        'message': 'Property not found'
    },
                    status=status.HTTP_404_NOT_FOUND)

  if property:
    try:
      start_date = request.data.get('start_date')
      end_date = request.data.get('end_date')
      number_of_nights = request.data.get('number_of_nights')
      total_price = request.data.get('total_price')
      guests = request.data.get('guests')

      property = Property.objects.get(pk=pk)

      Reservation.objects.create(
          property=property,
          created_by=request.user,  # <--- This matches your model field
          start_date=start_date,
          end_date=end_date,
          number_of_nights=number_of_nights,
          total_price=total_price,
          guests=guests)
      return Response(
          {
              'success': True,
              'message': 'Property booked successfully'
          },
          status=status.HTTP_201_CREATED)
    except Exception as e:
      return Response(
          {
              'success': False,
              'message': 'Invalid data',
              'error': str(e)
          },
          status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def property_reservations(request, pk):
  try:
    property = Property.objects.get(pk=pk)

  except Property.DoesNotExist:
    return Response({
        'success': False,
        'message': 'Property not found'
    },
                    status=status.HTTP_404_NOT_FOUND)

  reservations = Reservation.objects.filter(property=property)
  serializer = ReservationsListSerializer(reservations, many=True)
  return JsonResponse(serializer.data, safe=False)


@api_view(["POST"])
def toggle_favorite(request, pk):
  property = Property.objects.get(pk=pk)

  if request.user in property.favorited.all():
    property.favorited.remove(request.user)
    return JsonResponse({'is_favorite': False})
  else:
    property.favorited.add(request.user)
    return JsonResponse({'is_favorite': True})

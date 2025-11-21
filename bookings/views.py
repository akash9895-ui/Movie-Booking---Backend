from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import Movie, Show, Booking
from drf_yasg.utils import swagger_auto_schema
from .serializers import UserSerializer, MovieSerializer, ShowSerializer, BookingSerializer, LoginSerializer
from drf_yasg import openapi


# -------- Authentication --------
# Signup
class SignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

# Login
class LoginView(APIView):
    @swagger_auto_schema(request_body=LoginSerializer)
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        user = authenticate(username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token)
            })
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

# -------- Movie & Shows --------

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    @swagger_auto_schema(responses={200: MovieSerializer(many=True)})
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)


class ShowListView(generics.ListAPIView):
    serializer_class = ShowSerializer

    @swagger_auto_schema(responses={200: ShowSerializer(many=True)})
    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Show.objects.none()  # prevent error during schema generation
        movie_id = self.kwargs["pk"]
        return Show.objects.filter(movie_id=movie_id)


# -------- Bookings --------

class BookSeatView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @swagger_auto_schema(
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['seat_number'],
            properties={
                'seat_number': openapi.Schema(type=openapi.TYPE_INTEGER, description='Seat number to book')
            },
        ),
        responses={200: BookingSerializer()}
    )
    def post(self, request, pk):
        show = get_object_or_404(Show, pk=pk)
        seat_number = request.data.get("seat_number")

        if not seat_number or int(seat_number) < 1 or int(seat_number) > show.total_seats:
            return Response({"error": "Invalid seat number"}, status=status.HTTP_400_BAD_REQUEST)

        if Booking.objects.filter(show=show, seat_number=seat_number, status="booked").exists():
            return Response({"error": "Seat already booked"}, status=status.HTTP_400_BAD_REQUEST)

        booking = Booking.objects.create(
            user=request.user,
            show=show,
            seat_number=seat_number,
            status="booked"
        )
        serializer = BookingSerializer(booking)
        return Response(serializer.data)
    
class CancelBookingView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @swagger_auto_schema(responses={200: BookingSerializer()})
    def post(self, request, pk):
        booking = get_object_or_404(Booking, pk=pk, user=request.user)
        booking.status = "cancelled"
        booking.save()
        serializer = BookingSerializer(booking)
        return Response(serializer.data)
    
class MyBookingsView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    @swagger_auto_schema(responses={200: BookingSerializer(many=True)})
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)
    

class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        user = authenticate(username=username, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token)
            })
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


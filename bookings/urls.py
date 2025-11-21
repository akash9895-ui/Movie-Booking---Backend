from django.urls import path
from .views import (
    SignupView, LoginView, MovieListView, ShowListView,
    BookSeatView, CancelBookingView, MyBookingsView
)

urlpatterns = [
    path("signup/", SignupView.as_view(), name="signup"),
    path("login/", LoginView.as_view(), name="login"),
    path("movies/", MovieListView.as_view(), name="movies"),
    path("movies/<int:pk>/shows/", ShowListView.as_view(), name="shows"),
    path("shows/<int:pk>/book/", BookSeatView.as_view(), name="book-seat"),
    path("bookings/<int:pk>/cancel/", CancelBookingView.as_view(), name="cancel-booking"),
    path("my-bookings/", MyBookingsView.as_view(), name="my-bookings"),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-airport/', views.add_airport, name='add_airport'),
    path('add-route/', views.add_airport_route, name='add_airport_route'),
    path('search-nth-node/', views.search_nth_node, name='search_nth_node'),
    path('longest-duration/', views.longest_duration_node, name='longest_duration'),
    path('shortest-route/', views.shortest_route_between_airports, name='shortest_route'),
    path('route/<str:route_name>/', views.route_details, name='route_details'),
]
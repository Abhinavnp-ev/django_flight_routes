from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Min, Max, Q
from django.http import JsonResponse
from .models import Airport, AirportRoute
from .forms import AirportForm, AirportRouteForm, RouteSearchForm, ShortestRouteForm

def home(request):
    """
    Home page with summary statistics
    """
    context = {
        'total_airports': Airport.objects.count(),
        'total_routes': AirportRoute.objects.count(),
        'route_names': AirportRoute.objects.values_list('route_name', flat=True).distinct(),
    }
    return render(request, 'routes/home.html', context)


def add_airport(request):
    """
    View to add new airports
    """
    if request.method == 'POST':
        form = AirportForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Airport added successfully!')
            return redirect('add_airport')
    else:
        form = AirportForm()
    
    airports = Airport.objects.all().order_by('code')
    return render(request, 'routes/add_airport.html', {
        'form': form, 
        'airports': airports
    })


def add_airport_route(request):
    """
    View to add airport routes (airport code, position, duration)
    """
    if request.method == 'POST':
        form = AirportRouteForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Airport route added successfully!')
                return redirect('add_airport_route')
            except Exception as e:
                messages.error(request, f'Error adding route: {str(e)}')
    else:
        form = AirportRouteForm()
    
    routes = AirportRoute.objects.all().order_by('route_name', 'position')
    return render(request, 'routes/add_airport_route.html', {
        'form': form, 
        'routes': routes
    })


def search_nth_node(request):
    """
    Question 1: Find the Nth Left or Right Node in an Airport Route
    """
    form = RouteSearchForm()
    result = None
    
    if request.method == 'POST':
        form = RouteSearchForm(request.POST)
        if form.is_valid():
            route_name = form.cleaned_data['route_name']
            position_number = form.cleaned_data['position_number']
            direction = form.cleaned_data['direction']
            
            # Get all routes for the selected route name
            routes = AirportRoute.objects.filter(
                route_name=route_name
            ).order_by('position')
            
            if routes.exists():
                if direction == 'left':
                    # Nth from left (ascending order)
                    if position_number <= routes.count():
                        target_route = routes[position_number - 1]
                        result = {
                            'found': True,
                            'route': target_route,
                            'direction': 'Left',
                            'position_searched': position_number
                        }
                    else:
                        result = {
                            'found': False,
                            'message': f'Position {position_number} not found. Route has only {routes.count()} positions.'
                        }
                else:  # right
                    # Nth from right (descending order)
                    routes_desc = routes.order_by('-position')
                    if position_number <= routes_desc.count():
                        target_route = routes_desc[position_number - 1]
                        result = {
                            'found': True,
                            'route': target_route,
                            'direction': 'Right',
                            'position_searched': position_number
                        }
                    else:
                        result = {
                            'found': False,
                            'message': f'Position {position_number} not found. Route has only {routes.count()} positions.'
                        }
            else:
                result = {
                    'found': False,
                    'message': 'No routes found for the selected route name.'
                }
    
    return render(request, 'routes/search_nth_node.html', {
        'form': form, 
        'result': result
    })


def longest_duration_node(request):
    """
    Question 2: Find the Longest Node based on duration in the Airport
    """
    # Find the route with maximum duration
    longest_route = AirportRoute.objects.aggregate(Max('duration'))['duration__max']
    
    if longest_route:
        longest_routes = AirportRoute.objects.filter(
            duration=longest_route
        ).select_related('airport_code')
        
        context = {
            'longest_routes': longest_routes,
            'max_duration': longest_route
        }
    else:
        context = {
            'longest_routes': None,
            'max_duration': 0
        }
    
    return render(request, 'routes/longest_duration.html', context)


def shortest_route_between_airports(request):
    """
    Question 3: Find the Shortest Node based on duration Between Two Airports
    """
    form = ShortestRouteForm()
    result = None
    
    if request.method == 'POST':
        form = ShortestRouteForm(request.POST)
        if form.is_valid():
            from_airport = form.cleaned_data['from_airport']
            to_airport = form.cleaned_data['to_airport']
            
            # Find routes that include both airports
            # This is a simplified approach - in real scenarios, you might need
            # more complex pathfinding algorithms
            
            from_routes = set(AirportRoute.objects.filter(
                airport_code=from_airport
            ).values_list('route_name', flat=True))
            
            to_routes = set(AirportRoute.objects.filter(
                airport_code=to_airport
            ).values_list('route_name', flat=True))
            
            # Find common routes
            common_routes = from_routes.intersection(to_routes)
            
            if common_routes:
                shortest_duration = float('inf')
                shortest_route_info = None
                
                for route_name in common_routes:
                    # Get positions of both airports in this route
                    from_position = AirportRoute.objects.get(
                        route_name=route_name,
                        airport_code=from_airport
                    ).position
                    
                    to_position = AirportRoute.objects.get(
                        route_name=route_name,
                        airport_code=to_airport
                    ).position
                    
                    # Calculate total duration between these airports
                    min_pos = min(from_position, to_position)
                    max_pos = max(from_position, to_position)
                    
                    # Get all segments between these positions
                    segments = AirportRoute.objects.filter(
                        route_name=route_name,
                        position__gte=min_pos,
                        position__lte=max_pos
                    ).order_by('position')
                    
                    total_duration = sum(segment.duration for segment in segments)
                    
                    if total_duration < shortest_duration:
                        shortest_duration = total_duration
                        shortest_route_info = {
                            'route_name': route_name,
                            'segments': list(segments),
                            'total_duration': total_duration,
                            'from_position': from_position,
                            'to_position': to_position
                        }
                
                result = {
                    'found': True,
                    'route_info': shortest_route_info
                }
            else:
                result = {
                    'found': False,
                    'message': 'No common routes found between these airports.'
                }
    
    return render(request, 'routes/shortest_route.html', {
        'form': form, 
        'result': result
    })


def route_details(request, route_name):
    """
    Display detailed view of a specific route
    """
    routes = AirportRoute.objects.filter(
        route_name=route_name
    ).select_related('airport_code').order_by('position')
    
    if not routes.exists():
        messages.error(request, f'Route "{route_name}" not found.')
        return redirect('home')
    
    total_duration = sum(route.duration for route in routes)
    total_segments = routes.count()
    
    # Calculate average duration
    average_duration = total_duration / total_segments if total_segments > 0 else 0
    
    context = {
        'route_name': route_name,
        'routes': routes,
        'total_duration': total_duration,
        'total_segments': total_segments,
        'average_duration': average_duration,  # Add this line
    }
    
    return render(request, 'routes/route_details.html', context)
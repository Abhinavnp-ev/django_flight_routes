from django import forms
from django.core.exceptions import ValidationError
from .models import Airport, AirportRoute

class AirportForm(forms.ModelForm):
    """
    Form for adding new airports
    """
    class Meta:
        model = Airport
        fields = ['code', 'name', 'city', 'country']
        widgets = {
            'code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter airport code (e.g., LAX)',
                'style': 'text-transform: uppercase;'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter airport name'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city'
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter country'
            }),
        }

    def clean_code(self):
        """Ensure airport code is uppercase"""
        code = self.cleaned_data.get('code')
        if code:
            return code.upper()
        return code


class AirportRouteForm(forms.ModelForm):
    """
    Form for adding airport routes with airport code, position, and duration
    """
    class Meta:
        model = AirportRoute
        fields = ['airport_code', 'position', 'duration', 'route_name']
        widgets = {
            'airport_code': forms.Select(attrs={
                'class': 'form-select'
            }),
            'position': forms.Select(attrs={
                'class': 'form-select'
            }),
            'duration': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter duration in minutes',
                'min': '1'
            }),
            'route_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter route name (e.g., Route-A)'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add helpful labels and help text
        self.fields['airport_code'].label = "Airport"
        self.fields['position'].label = "Position in Route"
        self.fields['duration'].label = "Duration (minutes)"
        self.fields['route_name'].label = "Route Name"


class RouteSearchForm(forms.Form):
    """
    Form for searching Nth left or right node in airport routes - FIXED VERSION
    """
    DIRECTION_CHOICES = [
        ('left', 'Left (Lower Position Numbers)'),
        ('right', 'Right (Higher Position Numbers)'),
    ]

    route_name = forms.ChoiceField(
        choices=[],  # Will be populated in __init__
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Select Route"
    )
    position_number = forms.IntegerField(
        min_value=1,
        max_value=10,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter position number (1-10)'
        }),
        label="Nth Position"
    )
    direction = forms.ChoiceField(
        choices=DIRECTION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Direction"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Get unique route names for dropdown
        route_names = AirportRoute.objects.values_list(
            'route_name', flat=True
        ).distinct().order_by('route_name')
        
        # Create choices as tuples (value, display_name)
        choices = [('', 'Select a route')]
        for name in route_names:
            choices.append((name, name))
        
        self.fields['route_name'].choices = choices


class ShortestRouteForm(forms.Form):
    """
    Form for finding shortest route between two airports
    """
    from_airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="From Airport",
        empty_label="Select departure airport"
    )
    to_airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="To Airport",
        empty_label="Select destination airport"
    )

    def clean(self):
        cleaned_data = super().clean()
        from_airport = cleaned_data.get('from_airport')
        to_airport = cleaned_data.get('to_airport')

        if from_airport and to_airport and from_airport == to_airport:
            raise ValidationError("Departure and destination airports must be different")

        return cleaned_data
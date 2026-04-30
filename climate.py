import json
from typing import Dict, Any

# Mock cache storage for climate data
_climate_cache: Dict[str, Dict[str, Any]] = {}


def get_design_temperatures(location: str, provider: str = 'OpenWeatherMap') -> dict:
    """
    Returns dry bulb and wet bulb temperatures for the given location.

    This function simulates fetching climate data from a provider (OpenWeatherMap or Open-Meteo)
    and caches results to avoid repeated calls. In a real implementation, this would make
    HTTP requests to the respective APIs.

    Args:
        location: A string representing the location (e.g., "Cairo, Egypt").
        provider: The data provider to use (default: 'OpenWeatherMap').

    Returns:
        A dictionary with keys: 'dry_bulb_c', 'wet_bulb_c', and 'location'.

    Raises:
        ConnectionError: If the simulated API call fails.
        ValueError: If the location is invalid or data cannot be parsed.
    """
    # Normalize location for cache key
    cache_key = f"{location.lower()}_{provider.lower()}"
    
    # Check cache first
    if cache_key in _climate_cache:
        return _climate_cache[cache_key]

    # Simulate API call based on provider
    if provider == 'OpenWeatherMap':
        # Simulate OpenWeatherMap response
        try:
            # Mock data for known locations
            mock_data = {
                'Cairo, Egypt': {'dry_bulb_c': 35.0, 'wet_bulb_c': 22.0},
                'New York, USA': {'dry_bulb_c': 25.0, 'wet_bulb_c': 18.0},
                'London, UK': {'dry_bulb_c': 15.0, 'wet_bulb_c': 12.0}
            }
            
            if location in mock_data:
                result = {
                    'dry_bulb_c': mock_data[location]['dry_bulb_c'],
                    'wet_bulb_c': mock_data[location]['wet_bulb_c'],
                    'location': location
                }
            else:
                # Simulate a successful call for unknown locations with reasonable defaults
                result = {
                    'dry_bulb_c': 25.0,
                    'wet_bulb_c': 18.0,
                    'location': location
                }
        except Exception as e:
            raise ConnectionError(f"Failed to fetch data from OpenWeatherMap: {e}")
    
    elif provider == 'Open-Meteo':
        # Simulate Open-Meteo response
        try:
            # Mock data for known locations
            mock_data = {
                'Cairo, Egypt': {'dry_bulb_c': 34.5, 'wet_bulb_c': 21.5},
                'New York, USA': {'dry_bulb_c': 24.5, 'wet_bulb_c': 17.5},
                'London, UK': {'dry_bulb_c': 14.5, 'wet_bulb_c': 11.5}
            }
            
            if location in mock_data:
                result = {
                    'dry_bulb_c': mock_data[location]['dry_bulb_c'],
                    'wet_bulb_c': mock_data[location]['wet_bulb_c'],
                    'location': location
                }
            else:
                # Simulate a successful call for unknown locations with reasonable defaults
                result = {
                    'dry_bulb_c': 24.5,
                    'wet_bulb_c': 17.5,
                    'location': location
                }
        except Exception as e:
            raise ConnectionError(f"Failed to fetch data from Open-Meteo: {e}")
    
    else:
        raise ValueError(f"Unsupported provider: {provider}")

    # Validate result
    if not isinstance(result, dict) or 'dry_bulb_c' not in result or 'wet_bulb_c' not in result:
        raise ValueError("Invalid climate data received from provider")

    # Cache the result
    _climate_cache[cache_key] = result
    
    return result
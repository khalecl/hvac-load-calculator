import pytest
from climate import get_design_temperatures


def test_get_design_temperatures_happy_path():
    """Test successful retrieval of design temperatures for a known location."""
    result = get_design_temperatures("Cairo, Egypt", "OpenWeatherMap")
    assert isinstance(result, dict)
    assert 'dry_bulb_c' in result
    assert 'wet_bulb_c' in result
    assert 'location' in result
    assert result['location'] == "Cairo, Egypt"
    assert isinstance(result['dry_bulb_c'], float)
    assert isinstance(result['wet_bulb_c'], float)


def test_get_design_temperatures_unknown_location():
    """Test retrieval for an unknown location (should return reasonable defaults)."""
    result = get_design_temperatures("Unknown City, Atlantis", "Open-Meteo")
    assert isinstance(result, dict)
    assert 'dry_bulb_c' in result
    assert 'wet_bulb_c' in result
    assert result['location'] == "Unknown City, Atlantis"


def test_get_design_temperatures_invalid_provider():
    """Test that an invalid provider raises ValueError."""
    with pytest.raises(ValueError, match="Unsupported provider"):
        get_design_temperatures("Cairo, Egypt", "InvalidProvider")


def test_get_design_temperatures_caching():
    """Test that repeated calls with same parameters return cached data."""
    # First call
    result1 = get_design_temperatures("London, UK", "OpenWeatherMap")
    # Second call with same parameters
    result2 = get_design_temperatures("London, UK", "OpenWeatherMap")
    
    # Results should be identical (from cache)
    assert result1 == result2
    # And should be the same object (cache optimization)
    assert result1 is result2
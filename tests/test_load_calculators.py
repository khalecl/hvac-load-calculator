import pytest
from load_calculators import calculate_ashrae_rts, calculate_livestock


def test_calculate_ashrae_rts_happy_path():
    """Test ASHRAE RTS calculation with valid inputs."""
    building_data = {
        'type': 'office',
        'dimensions': {'length': 30, 'width': 40, 'height': 3.0, 'floors': 1},
        'construction': {'wall_type': 'curtain wall', 'roof_type': 'insulated slab'},
        'fenestration': {
            'windows': {'count': 10, 'width': 2, 'height': 2},
            'doors': {'count': 2}
        }
    }
    climate_data = {'dry_bulb_c': 35, 'wet_bulb_c': 25, 'location': 'Cairo, Egypt'}
    internal_loads = {
        'occupancy': {'count': 10, 'sensible': 100, 'latent': 50},
        'equipment': {'sensible': 500},
        'lighting': {'sensible': 300}
    }

    result = calculate_ashrae_rts(building_data, climate_data, internal_loads)
    
    assert 'total_cooling_btu_h' in result
    assert 'total_cooling_kw' in result
    assert 'components' in result
    assert len(result['components']) > 0
    assert result['total_cooling_btu_h'] > 0


def test_calculate_ashrae_rts_missing_key():
    """Test ASHRAE RTS calculation with missing required key."""
    building_data = {
        'type': 'office',
        'dimensions': {'length': 30, 'width': 40, 'height': 3.0, 'floors': 1}
        # Missing 'construction' and 'fenestration'
    }
    climate_data = {'dry_bulb_c': 35, 'wet_bulb_c': 25, 'location': 'Cairo, Egypt'}
    internal_loads = {
        'occupancy': {'count': 10, 'sensible': 100, 'latent': 50},
        'equipment': {'sensible': 500},
        'lighting': {'sensible': 300}
    }

    with pytest.raises(ValueError) as excinfo:
        calculate_ashrae_rts(building_data, climate_data, internal_loads)
    assert 'construction' in str(excinfo.value)


def test_calculate_livestock_happy_path():
    """Test livestock calculation with valid inputs."""
    building_data = {
        'type': 'chicken farm/poultry house',
        'dimensions': {'length': 120, 'width': 12, 'height': 3, 'floors': 1},
        'construction': {'wall_type': 'sandwich panel', 'roof_type': 'sandwich panel'},
        'fenestration': {'windows': {'count': 0}, 'doors': {'count': 2}}
    }
    climate_data = {'dry_bulb_c': 35, 'wet_bulb_c': 25, 'location': 'Cairo, Egypt'}
    livestock_data = {
        'species': 'broilers',
        'bird_count': 25000,
        'age_weeks': 5,
        'average_weight_kg': 2.5
    }

    result = calculate_livestock(building_data, climate_data, livestock_data)
    
    assert 'total_cooling_btu_h' in result
    assert 'total_cooling_kw' in result
    assert 'components' in result
    assert len(result['components']) > 0
    assert result['total_cooling_btu_h'] > 0


def test_calculate_livestock_missing_key():
    """Test livestock calculation with missing required key."""
    building_data = {
        'type': 'chicken farm/poultry house',
        'dimensions': {'length': 120, 'width': 12, 'height': 3, 'floors': 1},
        'construction': {'wall_type': 'sandwich panel', 'roof_type': 'sandwich panel'},
        'fenestration': {'windows': {'count': 0}, 'doors': {'count': 2}}
    }
    climate_data = {'dry_bulb_c': 35, 'wet_bulb_c': 25, 'location': 'Cairo, Egypt'}
    livestock_data = {
        'species': 'broilers',
        'bird_count': 25000,
        'age_weeks': 5
        # Missing 'average_weight_kg'
    }

    with pytest.raises(ValueError) as excinfo:
        calculate_livestock(building_data, climate_data, livestock_data)
    assert 'average_weight_kg' in str(excinfo.value)
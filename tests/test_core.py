import pytest
from core import calculate_load, convert_units


def test_calculate_load_happy_path():
    """Test calculate_load with valid input data."""
    input_data = {
        'building_type': 'office',
        'location': 'Cairo, Egypt',
        'dimensions': {
            'length': '30m',
            'width': '40m',
            'height': '3.0m',
            'floors': 8,
            'orientation': 'mixed'
        },
        'construction': {
            'wall_type': 'curtain wall with insulated core',
            'roof_type': 'insulated concrete slab',
            'insulation_r_value': 'high',
            'window_to_wall_ratio': 0.5
        },
        'fenestration': {
            'windows': {
                'count': 60,
                'size': '2m × 2.5m',
                'glazing_type': 'double low-E',
                'frame_material': 'thermally broken aluminum',
                'u_value': '1.8 W/m²·K',
                'shgc': 0.35
            },
            'doors': {
                'count': 4,
                'size': 'standard commercial doors'
            }
        },
        'occupancy': {
            'people_per_sqm': 0.1,
            'total_people': 120,
            'activity_level': 'office work'
        },
        'ventilation': {
            'cfm_per_person': 17,
            'cfm_per_sqft': 0.06,
            'ach_total': 6
        },
        'desired_indoor_conditions': {
            'temperature_c': 23,
            'relative_humidity_percent': 50
        },
        'internal_gains': {
            'lighting': '10 W/m²',
            'equipment': 'computers, monitors, printers'
        }
    }

    result = calculate_load(input_data, units='metric')
    assert isinstance(result, dict)
    assert 'total_cooling_kw' in result or 'total_cooling_btu_h' in result


def test_calculate_load_edge_case():
    """Test calculate_load with minimal valid input data."""
    input_data = {
        'building_type': 'school classroom',
        'location': 'Cairo, Egypt',
        'dimensions': {
            'length': '6m',
            'width': '7m',
            'height': '3m',
            'floors': 1,
            'orientation': 'east-facing windows'
        },
        'construction': {
            'wall_type': 'concrete block',
            'roof_type': 'concrete slab with insulation',
            'insulation_r_value': 'moderate'
        },
        'fenestration': {
            'windows': {
                'count': 1,
                'size': '2.5m × 4m',
                'glazing_type': 'double',
                'shgc': 'moderate'
            },
            'doors': {
                'count': 1,
                'size': 'standard classroom door'
            }
        }
    }

    result = calculate_load(input_data, units='imperial')
    assert isinstance(result, dict)


def test_calculate_load_error_case():
    """Test calculate_load with missing required keys."""
    input_data = {
        'building_type': 'office',
        'location': 'Cairo, Egypt'
    }

    with pytest.raises(KeyError):
        calculate_load(input_data)


def test_convert_units_happy_path():
    """Test convert_units with valid conversion."""
    assert convert_units(25, 'c', 'f') == 77.0
    assert convert_units(77, 'f', 'c') == 25.0


def test_convert_units_edge_case():
    """Test convert_units with zero value."""
    assert convert_units(0, 'm', 'ft') == 0.0


def test_convert_units_error_case():
    """Test convert_units with unsupported conversion."""
    with pytest.raises(ValueError):
        convert_units(10, 'kg', 'lb')
import math
from typing import Dict, List


def calculate_ashrae_rts(building_data: dict, climate_data: dict, internal_loads: dict) -> dict:
    """
    Calculates load using ASHRAE RTS method.

    Args:
        building_data: Dictionary containing building properties (type, dimensions, construction, fenestration).
        climate_data: Dictionary containing climate data (dry_bulb_c, wet_bulb_c, location).
        internal_loads: Dictionary containing internal loads (occupancy, equipment, lighting).

    Returns:
        Dictionary with keys: total_cooling_btu_h, total_cooling_kw, components (list of dicts).

    Raises:
        ValueError: If required keys are missing or values are invalid.
    """
    # Validate inputs
    required_building_keys = ['type', 'dimensions', 'construction', 'fenestration']
    required_climate_keys = ['dry_bulb_c', 'wet_bulb_c', 'location']
    required_internal_keys = ['occupancy', 'equipment', 'lighting']

    for key in required_building_keys:
        if key not in building_data:
            raise ValueError(f"Missing required key in building_data: {key}")
    for key in required_climate_keys:
        if key not in climate_data:
            raise ValueError(f"Missing required key in climate_data: {key}")
    for key in required_internal_keys:
        if key not in internal_loads:
            raise ValueError(f"Missing required key in internal_loads: {key}")

    # Extract dimensions
    dimensions = building_data['dimensions']
    length = dimensions.get('length', 0)
    width = dimensions.get('width', 0)
    height = dimensions.get('height', 0)
    floors = dimensions.get('floors', 1)

    # Calculate volume and area
    volume = length * width * height * floors
    area = length * width * floors

    # Calculate envelope loads (simplified)
    # Using fixed U-values for demonstration
    wall_u_value = 0.5  # W/m²·K
    roof_u_value = 0.3  # W/m²·K
    window_u_value = 2.5  # W/m²·K

    # Calculate envelope areas (simplified)
    wall_area = 2 * (length + width) * height * floors
    roof_area = length * width
    window_area = 0
    if 'fenestration' in building_data:
        fenestration = building_data['fenestration']
        if 'windows' in fenestration:
            windows = fenestration['windows']
            window_area = windows.get('count', 0) * (windows.get('width', 0) * windows.get('height', 0))

    # Calculate conduction loads
    delta_t = climate_data['dry_bulb_c'] - 22  # Assuming indoor temperature of 22°C
    wall_load = wall_area * wall_u_value * delta_t
    roof_load = roof_area * roof_u_value * delta_t
    window_load = window_area * window_u_value * delta_t

    # Calculate internal loads
    occupancy_load = internal_loads['occupancy'].get('sensible', 0) * internal_loads['occupancy'].get('count', 0)
    equipment_load = internal_loads['equipment'].get('sensible', 0)
    lighting_load = internal_loads['lighting'].get('sensible', 0)

    # Calculate total sensible load
    total_sensible_w = wall_load + roof_load + window_load + occupancy_load + equipment_load + lighting_load
    total_sensible_btu_h = total_sensible_w * 3.412  # Convert W to Btu/h

    # Calculate latent loads (simplified)
    occupancy_latent = internal_loads['occupancy'].get('latent', 0) * internal_loads['occupancy'].get('count', 0)
    total_latent_w = occupancy_latent
    total_latent_btu_h = total_latent_w * 3.412

    # Calculate total cooling load
    total_cooling_btu_h = total_sensible_btu_h + total_latent_btu_h
    total_cooling_kw = total_cooling_btu_h / 3412

    # Prepare result
    result = {
        'total_cooling_btu_h': total_cooling_btu_h,
        'total_cooling_kw': total_cooling_kw,
        'components': [
            {'name': 'wall_load', 'value_btu_h': wall_load * 3.412},
            {'name': 'roof_load', 'value_btu_h': roof_load * 3.412},
            {'name': 'window_load', 'value_btu_h': window_load * 3.412},
            {'name': 'occupancy_sensible', 'value_btu_h': occupancy_load * 3.412},
            {'name': 'equipment_sensible', 'value_btu_h': equipment_load * 3.412},
            {'name': 'lighting_sensible', 'value_btu_h': lighting_load * 3.412},
            {'name': 'occupancy_latent', 'value_btu_h': occupancy_latent * 3.412}
        ]
    }

    return result


def calculate_livestock(building_data: dict, climate_data: dict, livestock_data: dict) -> dict:
    """
    Calculates load for poultry houses using animal heat and moisture models.

    Args:
        building_data: Dictionary containing building properties (type, dimensions, construction, fenestration).
        climate_data: Dictionary containing climate data (dry_bulb_c, wet_bulb_c, location).
        livestock_data: Dictionary containing livestock properties (species, bird_count, age_weeks, average_weight_kg).

    Returns:
        Dictionary with keys: total_cooling_btu_h, total_cooling_kw, components (list of dicts).

    Raises:
        ValueError: If required keys are missing or values are invalid.
    """
    # Validate inputs
    required_building_keys = ['type', 'dimensions', 'construction', 'fenestration']
    required_climate_keys = ['dry_bulb_c', 'wet_bulb_c', 'location']
    required_livestock_keys = ['species', 'bird_count', 'age_weeks', 'average_weight_kg']

    for key in required_building_keys:
        if key not in building_data:
            raise ValueError(f"Missing required key in building_data: {key}")
    for key in required_climate_keys:
        if key not in climate_data:
            raise ValueError(f"Missing required key in climate_data: {key}")
    for key in required_livestock_keys:
        if key not in livestock_data:
            raise ValueError(f"Missing required key in livestock_data: {key}")

    # Extract dimensions
    dimensions = building_data['dimensions']
    length = dimensions.get('length', 0)
    width = dimensions.get('width', 0)
    height = dimensions.get('height', 0)
    floors = dimensions.get('floors', 1)

    # Calculate volume and area
    volume = length * width * height * floors
    area = length * width * floors

    # Calculate animal heat and moisture (simplified model for broilers)
    bird_count = livestock_data['bird_count']
    age_weeks = livestock_data['age_weeks']
    weight_kg = livestock_data['average_weight_kg']

    # Sensible heat per bird (W) - simplified model
    sensible_heat_per_bird = 1.5 + (age_weeks * 0.1) + (weight_kg * 0.2)
    total_sensible_heat_w = bird_count * sensible_heat_per_bird

    # Latent heat per bird (W) - simplified model
    latent_heat_per_bird = 1.0 + (age_weeks * 0.05) + (weight_kg * 0.1)
    total_latent_heat_w = bird_count * latent_heat_per_bird

    # Calculate envelope loads (simplified)
    # Using fixed U-values for demonstration
    wall_u_value = 1.0  # W/m²·K (less insulation for poultry houses)
    roof_u_value = 0.8  # W/m²·K

    # Calculate envelope areas (simplified)
    wall_area = 2 * (length + width) * height * floors
    roof_area = length * width

    # Calculate conduction loads
    delta_t = climate_data['dry_bulb_c'] - 22  # Assuming indoor temperature of 22°C
    wall_load = wall_area * wall_u_value * delta_t
    roof_load = roof_area * roof_u_value * delta_t

    # Calculate total cooling load
    total_sensible_w = wall_load + roof_load + total_sensible_heat_w
    total_latent_w = total_latent_heat_w
    total_cooling_btu_h = (total_sensible_w + total_latent_w) * 3.412
    total_cooling_kw = total_cooling_btu_h / 3412

    # Prepare result
    result = {
        'total_cooling_btu_h': total_cooling_btu_h,
        'total_cooling_kw': total_cooling_kw,
        'components': [
            {'name': 'wall_load', 'value_btu_h': wall_load * 3.412},
            {'name': 'roof_load', 'value_btu_h': roof_load * 3.412},
            {'name': 'animal_sensible', 'value_btu_h': total_sensible_heat_w * 3.412},
            {'name': 'animal_latent', 'value_btu_h': total_latent_heat_w * 3.412}
        ]
    }

    return result
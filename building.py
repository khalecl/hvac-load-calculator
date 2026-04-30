import typing

# Predefined material properties database
_BUILDING_PROPERTIES_DB = {
    "chicken farm/poultry house": {
        "wall_u_value": 0.45,  # W/m²·K
        "roof_u_value": 0.40,
        "floor_u_value": 0.50,
        "infiltration_ach": 0.5,
        "internal_gains_sensible": 15.0,  # W/m²
        "internal_gains_latent": 12.0
    },
    "hospital ward": {
        "wall_u_value": 0.30,
        "roof_u_value": 0.25,
        "floor_u_value": 0.35,
        "infiltration_ach": 0.2,
        "internal_gains_sensible": 12.0,
        "internal_gains_latent": 8.0
    },
    "school classroom": {
        "wall_u_value": 0.35,
        "roof_u_value": 0.30,
        "floor_u_value": 0.40,
        "infiltration_ach": 0.3,
        "internal_gains_sensible": 10.0,
        "internal_gains_latent": 6.0
    },
    "office": {
        "wall_u_value": 0.28,
        "roof_u_value": 0.22,
        "floor_u_value": 0.30,
        "infiltration_ach": 0.1,
        "internal_gains_sensible": 18.0,
        "internal_gains_latent": 5.0
    }
}

# Fenestration database
_FENESTRATION_DB = {
    "single": {"u_value": 5.6, "shgc": 0.85},
    "double": {"u_value": 2.8, "shgc": 0.72},
    "double low-E": {"u_value": 1.8, "shgc": 0.35},
    "triple": {"u_value": 1.2, "shgc": 0.60},
    "triple low-E": {"u_value": 0.8, "shgc": 0.25}
}


def get_building_properties(building_type: str, input_data: dict) -> dict:
    """
    Returns standardized building properties including U-values and SHGC.
    Allows manual override via input_data.

    Args:
        building_type: One of the predefined building types.
        input_data: Dictionary that may contain override values under keys like
                    wall_u_value, roof_u_value, etc.

    Returns:
        Dictionary with keys: wall_u_value, roof_u_value, floor_u_value,
        infiltration_ach, internal_gains_sensible, internal_gains_latent.

    Raises:
        KeyError: If building_type is not found in the database.
    """
    if building_type not in _BUILDING_PROPERTIES_DB:
        raise KeyError(f"Unknown building type: {building_type}")

    props = _BUILDING_PROPERTIES_DB[building_type].copy()

    # Allow overrides from input_data
    if "wall_u_value" in input_data:
        props["wall_u_value"] = input_data["wall_u_value"]
    if "roof_u_value" in input_data:
        props["roof_u_value"] = input_data["roof_u_value"]
    if "floor_u_value" in input_data:
        props["floor_u_value"] = input_data["floor_u_value"]
    if "infiltration_ach" in input_data:
        props["infiltration_ach"] = input_data["infiltration_ach"]
    if "internal_gains_sensible" in input_data:
        props["internal_gains_sensible"] = input_data["internal_gains_sensible"]
    if "internal_gains_latent" in input_data:
        props["internal_gains_latent"] = input_data["internal_gains_latent"]

    return props


def get_fenestration_properties(window_type: str) -> dict:
    """
    Retrieves U-value and SHGC from the fenestration database.

    Args:
        window_type: One of: 'single', 'double', 'double low-E', 'triple', 'triple low-E'.

    Returns:
        Dictionary with keys: u_value (W/m²·K), shgc (dimensionless).

    Raises:
        KeyError: If window_type is not found in the database.
    """
    if window_type not in _FENESTRATION_DB:
        raise KeyError(f"Unknown window type: {window_type}")
    return _FENESTRATION_DB[window_type].copy()

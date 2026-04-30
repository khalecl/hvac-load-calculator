import climate
import building
import load_calculators


def calculate_load(input_data: dict, units: str = 'metric') -> dict:
    """
    Orchestrates the load calculation based on building type and selected method.

    Args:
        input_data: A dictionary containing building and climate data.
        units: Unit system to use ('metric' or 'imperial'). Defaults to 'metric'.

    Returns:
        A dictionary containing the load calculation results.

    Raises:
        ValueError: If required keys are missing or units are invalid.
        KeyError: If required keys are missing from input_data.
    """
    required_keys = {
        'building_type',
        'location',
        'dimensions',
        'construction',
        'fenestration'
    }

    if not all(key in input_data for key in required_keys):
        missing_keys = required_keys - input_data.keys()
        raise KeyError(f"Missing required keys in input_data: {missing_keys}")

    if units not in ('metric', 'imperial'):
        raise ValueError("Units must be either 'metric' or 'imperial'.")

    # Get climate data
    try:
        climate_data = climate.get_design_temperatures(
            input_data['location']
        )
    except Exception as e:
        raise ValueError(f"Failed to get climate data: {e}")

    # Get building properties
    building_data = building.get_building_properties(
        input_data['building_type'],
        input_data
    )

    # Determine calculation method based on building type
    building_type = input_data['building_type'].lower()
    if 'poultry' in building_type or 'chicken' in building_type:
        livestock_data = input_data.get('livestock', {})
        result = load_calculators.calculate_livestock(
            building_data,
            climate_data,
            livestock_data
        )
    else:
        internal_loads = input_data.get('internal_gains', {})
        result = load_calculators.calculate_ashrae_rts(
            building_data,
            climate_data,
            internal_loads
        )

    # Convert units if necessary
    if units == 'imperial':
        result = _convert_result_to_imperial(result)

    return result


def convert_units(value: float, from_unit: str, to_unit: str) -> float:
    """
    Converts between metric and imperial units.

    Args:
        value: The value to convert.
        from_unit: The unit to convert from.
        to_unit: The unit to convert to.

    Returns:
        The converted value.

    Raises:
        ValueError: If the unit conversion is not supported.
    """
    conversion_factors = {
        ('c', 'f'): lambda c: c * 9/5 + 32,
        ('f', 'c'): lambda f: (f - 32) * 5/9,
        ('m', 'ft'): lambda m: m * 3.28084,
        ('ft', 'm'): lambda ft: ft / 3.28084,
        ('m2', 'ft2'): lambda m2: m2 * 10.7639,
        ('ft2', 'm2'): lambda ft2: ft2 / 10.7639,
        ('kw', 'btu_h'): lambda kw: kw * 3412.14,
        ('btu_h', 'kw'): lambda btu_h: btu_h / 3412.14
    }

    key = (from_unit.lower(), to_unit.lower())
    if key not in conversion_factors:
        raise ValueError(f"Unsupported unit conversion: {from_unit} to {to_unit}")

    return conversion_factors[key](value)


def _convert_result_to_imperial(result: dict) -> dict:
    """
    Helper function to convert result units from metric to imperial.

    Args:
        result: The result dictionary in metric units.

    Returns:
        The result dictionary with units converted to imperial.
    """
    converted_result = result.copy()

    # Convert temperature values
    if 'climate_data' in converted_result:
        climate_data = converted_result['climate_data']
        if 'dry_bulb_c' in climate_data:
            climate_data['dry_bulb_f'] = convert_units(
                climate_data.pop('dry_bulb_c'), 'c', 'f'
            )
        if 'wet_bulb_c' in climate_data:
            climate_data['wet_bulb_f'] = convert_units(
                climate_data.pop('wet_bulb_c'), 'c', 'f'
            )

    # Convert load values
    if 'total_cooling_kw' in converted_result:
        converted_result['total_cooling_btu_h'] = convert_units(
            converted_result.pop('total_cooling_kw'), 'kw', 'btu_h'
        )

    # Convert component values if present
    if 'components' in converted_result:
        for component in converted_result['components']:
            if 'value_kw' in component:
                component['value_btu_h'] = convert_units(
                    component.pop('value_kw'), 'kw', 'btu_h'
                )

    return converted_result
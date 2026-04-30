# HVAC Load Calculator

A Python tool for calculating HVAC cooling and heating loads (BTU/h or kW) for various building types, including chicken farms, hospital wards, school classrooms, and offices.

## Installation

```bash
git clone https://github.com/yourusername/hvac-load-calculator.git
cd hvac-load-calculator
pip install -r requirements.txt
```

## Usage

```python
from hvac_calculator import calculate_load

# Example: school classroom
result = calculate_load(
    building_type="school_classroom",
    location="Cairo, Egypt",
    dimensions={"length": 6, "width": 7, "height": 3, "floors": 1},
    occupancy={"students": 25, "teachers": 1},
    desired_indoor_temp=22,
    # ... additional parameters
)
print(result.total_cooling_load_btu_h)
```

Or via web form (see `app.py` for Flask implementation).

## Modules

- **climate** – Fetches outdoor design conditions (OpenWeatherMap / Open-Meteo)
- **building** – Defines building envelope, fenestration, and construction properties
- **load_calculators** – Implements ASHRAE RTS, CLTD/CLF, ACCA Manual J, and livestock-specific models
- **core** – Orchestrates calculation flow, method selection, and unit conversion

## Known Limitations

- Livestock module currently supports only broilers and layers
- Climate data requires internet access (OpenWeatherMap API key optional)
- Simplified CLTD/CLF method is marked as approximate
- Residential calculations use Manual J defaults; custom inputs may require manual override
import random
import time

MANUFACTURERS = [
    "Murata", "TDK", "AVX", "KEMET", "Vishay", "Panasonic", "Samsung", "Intel", 
    "Texas Instruments", "Analog Devices", "STMicroelectronics", "Infineon",
    "NXP", "ON Semiconductor", "Rohm", "Yageo", "Bourns", "Coilcraft",
    "Wurth Electronics", "Fairchild", "Maxim Integrated", "Linear Technology"
]

COMPONENT_KINDS = [
    "Capacitor", "Resistor", "Inductor", "Diode", "Transistor", "IC", "Connector",
    "Crystal", "Oscillator", "Relay", "Switch", "Sensor", "LED", "Transformer",
    "Fuse", "Thermistor", "Varistor", "Optocoupler", "Amplifier", "Regulator"
]

STATUSES = ["Active", "Discontinued", "NRND", "Obsolete", "Preview", "Production"]

TEMPERATURE_CHARACTERISTICS = [
    "X7R", "X5R", "NP0", "C0G", "Y5V", "Z5U", "X8R", "X6S", "X7S", "X6T"
]

SPECIFIC_APPLICATIONS = [
    "Power Supply", "Audio", "RF", "Digital", "Analog", "Automotive", "Industrial",
    "Consumer", "Medical", "Military", "Telecommunications", "Computing", "IoT",
    "Lighting", "Motor Control", "Sensor Interface", "Data Acquisition"
]

CHARACTERISTICS = [
    "High Temperature", "Low ESR", "High Frequency", "Low Noise", "Precision",
    "High Voltage", "Low Power", "Fast Switching", "High Current", "Miniature",
    "Surface Mount", "Through Hole", "Automotive Grade", "Industrial Grade",
    "Military Grade", "RoHS Compliant", "Lead Free", "Halogen Free"
]

PACKAGING_TYPES = [
    "Tape & Reel", "Cut Tape", "Bulk", "Tube", "Tray", "Strip", "Bag", "Box"
]

def generate_component_data():
    """Generate 1000 realistic component records based on COMPONENTS_SCHEMA"""
    
    components = []
    base_time = int(time.time())
    
    for i in range(1000):
        # Generate unique ID and part number
        component_id = f"COMP_{i+1:06d}"
        part_number = f"{random.choice(['MUR', 'TDK', 'AVX', 'KEM', 'VIS'])}{random.randint(1000, 9999)}-{random.choice(['A', 'B', 'C', 'D'])}"
        
        # Generate name based on kind
        kind = random.choice(COMPONENT_KINDS)
        name = f"{kind} {part_number}"
        
        # Generate manufacturer
        manufacturer = random.choice(MANUFACTURERS)
        
        # Generate status
        status = random.choice(STATUSES)
        
        # Generate description
        descriptions = [
            f"High-performance {kind.lower()} for {random.choice(['industrial', 'automotive', 'consumer', 'medical'])} applications",
            f"Precision {kind.lower()} with {random.choice(['low ESR', 'high stability', 'wide temperature range', 'miniature size'])}",
            f"Surface-mount {kind.lower()} suitable for {random.choice(['RF circuits', 'power supplies', 'digital systems', 'analog circuits'])}",
            f"Automotive-grade {kind.lower()} with {random.choice(['extended temperature range', 'high reliability', 'AEC-Q200 qualification', 'lead-free construction'])}"
        ]
        description = random.choice(descriptions)
        
        # Generate electrical characteristics
        capacitance_pf = random.choice([1, 10, 100, 1000, 10000, 100000, 1000000]) if kind == "Capacitor" else None
        rated_voltage = random.choice([5, 10, 16, 25, 50, 100, 200, 400, 630, 1000]) if kind in ["Capacitor", "Diode"] else None
        
        # Generate capacitance and voltage text
        capacitance_text = f"{capacitance_pf/1000:.1f}pF" if capacitance_pf and capacitance_pf < 1000 else f"{capacitance_pf/1000000:.1f}μF" if capacitance_pf else None
        voltage_text = f"{rated_voltage}V" if rated_voltage else None
        
        # Generate temperature characteristic
        temperature_characteristic = random.choice(TEMPERATURE_CHARACTERISTICS) if kind == "Capacitor" else None
        
        # Generate applications and characteristics
        num_apps = random.randint(1, 3)
        specific_applications = random.sample(SPECIFIC_APPLICATIONS, num_apps)
        
        num_chars = random.randint(1, 4)
        characteristics = random.sample(CHARACTERISTICS, num_chars)
        
        # Generate physical dimensions
        mass = round(random.uniform(0.001, 50.0), 3)
        length_mm = round(random.uniform(1.0, 50.0), 1)
        width_mm = round(random.uniform(1.0, 25.0), 1)
        thickness_mm = round(random.uniform(0.5, 10.0), 1)
        size_code_inch = round(random.uniform(0.04, 2.0), 2)
        
        # Generate packages
        num_packages = random.randint(1, 3)
        packages = []
        packaging_types = []
        quantities = []
        specifications = []
        
        for _ in range(num_packages):
            pkg_type = random.choice(PACKAGING_TYPES)
            qty = random.randint(100, 10000)
            spec = f"{qty}pcs {pkg_type}"
            
            packages.append({
                "packaging_type": pkg_type,
                "quantity": qty,
                "specifications": [spec]
            })
            packaging_types.append(pkg_type)
            quantities.append(qty)
            specifications.append(spec)
        
        # Generate compliance flags
        reach_support = random.choice([True, False])
        rohs_support = random.choice([True, False])
        
        # Generate operating temperature
        temp_min = random.randint(-55, -10)
        temp_max = random.randint(85, 150)
        
        # Generate calculated fields
        if capacitance_pf:
            if capacitance_pf < 10:
                capacitance_range = "1-10pF"
            elif capacitance_pf < 100:
                capacitance_range = "10-100pF"
            elif capacitance_pf < 1000:
                capacitance_range = "100-1000pF"
            else:
                capacitance_range = "1-10μF"
        else:
            capacitance_range = None
            
        if rated_voltage:
            if rated_voltage <= 25:
                voltage_range = "0-25V"
            elif rated_voltage <= 50:
                voltage_range = "25-50V"
            elif rated_voltage <= 100:
                voltage_range = "50-100V"
            else:
                voltage_range = "100V+"
        else:
            voltage_range = None
            
        # Generate size category
        total_size = length_mm * width_mm
        if total_size < 10:
            size_category = "Small"
        elif total_size < 50:
            size_category = "Medium"
        else:
            size_category = "Large"
        
        # Generate timestamps
        created_at = base_time - random.randint(0, 365*24*3600)  # Within last year
        updated_at = created_at + random.randint(0, 30*24*3600)  # Updated within last month
        release_date = created_at - random.randint(0, 180*24*3600)  # Released before creation
        # Generate searchable content
        searchable_content = f"{name} {manufacturer} {kind} {description} {packaging_types}"
        
        """
        name: c190923123
        kind: capacitor
        manufacturer: Murata
        description: High-performance capacitor for industrial applications
        packaging_types: Tape & Reel, Bulk
        
        manufacturer murata, tape & Reel
        """
        component = {
            "id": component_id,
            "name": name,
            "part_number": part_number,
            "kind": kind,
            "manufacturer_name": manufacturer,
            "status": status,
            "description": description,
            "searchable_content": searchable_content,
            "capacitance_text": capacitance_text,
            "voltage_text": voltage_text,
            "temperature_characteristic": temperature_characteristic,
            "specific_applications": specific_applications,
            "characteristics": characteristics,
            "mass": mass,
            "length_mm": length_mm,
            "width_mm": width_mm,
            "thickness_mm": thickness_mm,
            "size_code_inch": size_code_inch,
            "packages": packages,
            "packages.packaging_type": packaging_types,
            "packages.quantity": quantities,
            "packages.specifications": specifications,
            "reach_support": reach_support,
            "rohs_support": rohs_support,
            "rated_voltage": rated_voltage,
            "capacitance_pf": capacitance_pf,
            "operating_temperature_min_c": temp_min,
            "operating_temperature_max_c": temp_max,
            "capacitance_range": capacitance_range,
            "voltage_range": voltage_range,
            "size_category": size_category,
            "created_at": created_at,
            "updated_at": updated_at,
            "release_date": release_date
        }
        
        components.append(component)
    
    return components

# Generate the dataset
# components_dataset = generate_component_data()

# # Save to JSON file
# import json
# with open('components_dataset.json', 'w') as f:
#     json.dump(components_dataset, f, indent=2)

# # Print summary
# print(f"Generated {len(components_dataset)} components")
# print(f"Schema fields: {len(COMPONENTS_SCHEMA['fields'])}")
# print(f"Sample component keys: {list(components_dataset[0].keys())}")
# print(f"Dataset saved to components_dataset.json")
# print(f"First component: {components_dataset[0]}")

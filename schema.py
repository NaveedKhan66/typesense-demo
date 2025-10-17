string_array_type = "string[]"

COMPONENTS_SCHEMA = {
    "name": "components",
    "fields": [
        # Core identification
        {"name": "id", "type": "string"},
        {"name": "name", "type": "string"},
        {"name": "part_number", "type": "string"},
        # Categorical fields with faceting
        {"name": "kind", "type": "string", "facet": True},
        {"name": "manufacturer_name", "type": "string", "facet": True},
        {"name": "status", "type": "string", "facet": True},
        # Text fields for general search
        {"name": "description", "type": "string", "optional": True},
        {"name": "searchable_content", "type": "string"},  # Keep for general search
        {
            "name": "capacitance_text",
            "type": "string",
            "optional": True,
        },  # "1.0pF", "10pF" etc
        {
            "name": "voltage_text",
            "type": "string",
            "optional": True,
        },  # "16V", "25V" etc
        {
            "name": "temperature_characteristic",
            "type": "string",
            "facet": True,
            "optional": True,
        },
        # Arrays for multi-value faceting
        {
            "name": "specific_applications",
            "type": string_array_type,
            "facet": True,
            "optional": True,
        },
        {
            "name": "characteristics",
            "type": string_array_type,
            "facet": True,
            "optional": True,
        },
        # Numeric fields for exact matching and range filtering
        {"name": "mass", "type": "float", "optional": True, "facet": True},
        {"name": "length_mm", "type": "float", "optional": True, "facet": True},
        {"name": "width_mm", "type": "float", "optional": True, "facet": True},
        {"name": "thickness_mm", "type": "float", "optional": True, "facet": True},
        {"name": "size_code_inch", "type": "float", "optional": True, "facet": True},
        # Packaging information as object array (maintains data relationships)
        {
            "name": "packages",
            "type": "object[]",
            "optional": True,
            "facet": True,
        },
        {
            "name": "packages.packaging_type",
            "type": string_array_type,
            "facet": True,
            "optional": True,
        },
        {"name": "packages.quantity", "type": "int32[]", "optional": True},
        {
            "name": "packages.specifications",
            "type": string_array_type,
            "facet": True,
            "optional": True,
        },
        # Boolean facets for compliance
        {"name": "reach_support", "type": "bool", "facet": True, "optional": True},
        {"name": "rohs_support", "type": "bool", "facet": True, "optional": True},
        # Electrical characteristics with faceting
        {"name": "rated_voltage", "type": "float", "optional": True, "facet": True},
        {"name": "capacitance_pf", "type": "float", "optional": True, "facet": True},
        # Terminal and packaging
        # Operating conditions
        {
            "name": "operating_temperature_min_c",
            "type": "float",
            "optional": True,
            "facet": True,
        },
        {
            "name": "operating_temperature_max_c",
            "type": "float",
            "optional": True,
            "facet": True,
        },
        # Calculated fields for better filtering
        {
            "name": "capacitance_range",
            "type": "string",
            "facet": True,
            "optional": True,
        },  # "1-10pF", "10-100pF"
        {
            "name": "voltage_range",
            "type": "string",
            "facet": True,
            "optional": True,
        },  # "0-25V", "25-50V"
        {
            "name": "size_category",
            "type": "string",
            "facet": True,
            "optional": True,
        },  # "Small", "Medium", "Large"
        # Timestamps
        {"name": "created_at", "type": "int64"},
        {"name": "updated_at", "type": "int64"},
        {"name": "release_date", "type": "int64", "optional": True},
    ],
    "default_sorting_field": "created_at",
    "enable_nested_fields": True
}

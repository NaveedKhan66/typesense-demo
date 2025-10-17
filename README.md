# Typesense KT Session - Electronic Components Search

This project demonstrates Typesense's capabilities for building a powerful search engine for electronic components, including Natural Language Search (NLS) features using AI models.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Typesense Installation](#typesense-installation)
- [Project Setup](#project-setup)
- [Running the Demo](#running-the-demo)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Natural Language Search](#natural-language-search)
- [Troubleshooting](#troubleshooting)

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Typesense server
- (Optional) Docker for containerized Typesense

## Typesense Installation

### Option 1: Using Homebrew (macOS)

```bash
# Install Typesense using Homebrew
brew install typesense/typesense/typesense

# Verify installation
typesense-server --version
```

### Option 2: Using Docker

```bash
# Pull the latest Typesense Docker image
docker pull typesense/typesense:latest

# Run Typesense in a container
docker run -p 8108:8108 -v/tmp/typesense-data:/data typesense/typesense:latest \
  --data-dir=/data --api-key=xyz --enable-cors
```

### Option 3: Direct Download

Download the latest release from [Typesense GitHub releases](https://github.com/typesense/typesense/releases) and extract the binary.

## Project Setup

1. **Clone or download this project**
   ```bash
   git clone <repository-url>
   cd typesense-kt
   ```

2. **Create a Python virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install typesense requests
   ```

4. **Start Typesense Server**
   ```bash
   # Create a data directory
   mkdir -p ./data
   
   # Start Typesense server
   typesense-server --data-dir=./data --api-key=xyz --enable-cors
   ```
   
   The server will start on `http://localhost:8108` with:
   - Data directory: `./data`
   - API key: `xyz`
   - CORS enabled for web applications

## Running the Demo

### Step 1: Generate Sample Data and Create Collection

```bash
python main.py
```

This script will:
- Delete any existing "components" collection
- Create a new collection with the defined schema
- Generate 1000 sample electronic components
- Import the data into Typesense

### Step 2: Test Basic Search

The `main.py` script includes basic search examples. You can uncomment the search functions to test:

```python
# Uncomment these lines in main.py to test basic search
search_basic()      # Search for "Murata" components
search_with_filter() # Search with voltage range filters
```

### Step 3: Set Up Natural Language Search (Optional)

1. **Configure your AI model API key**
   
   Edit `variables.py` and add your model API key:
   ```python
   MODEL_API_KEY = "your-model-api-key-here"
   ```

2. **Create the NL Search Model**
   ```bash
   python create_nl_model.py
   ```
   
   This creates a Natural Language Search model using Google's Gemini model. You can customize:
   - Model ID and name in `create_nl_model.py`
   - System prompt for component search behavior
   - Model parameters (temperature, max_bytes, etc.)

3. **Test Natural Language Search**
   ```bash
   python nl_search.py
   ```
   
   This will prompt you to enter natural language queries like:
   - "Find capacitors with 10V rating"
   - "Show me Murata components for automotive use"
   - "High temperature resistors under 5mm"

## Project Structure

```
typesense-kt/
├── README.md              # This file
├── main.py                # Main demo script - creates collection and imports data
├── schema.py              # Typesense collection schema definition
├── dataset.py             # Sample data generation (1000 electronic components)
├── variables.py           # Configuration and Typesense client setup
├── create_nl_model.py     # Natural Language Search model creation
├── nl_search.py           # NL search demo and testing
├── .gitignore            # Git ignore file
└── data/                 # Typesense data directory (created when server starts)
```

## Configuration

### Schema Customization (`schema.py`)

The schema defines the structure of your electronic components collection:

- **Core fields**: `id`, `name`, `part_number`, `kind`, `manufacturer_name`
- **Searchable content**: `description`, `searchable_content`
- **Faceted fields**: `status`, `temperature_characteristic`, `specific_applications`
- **Numeric ranges**: `rated_voltage`, `capacitance_pf`, `operating_temperature_*`
- **Packaging info**: `packages` (object array with type, quantity, specifications)

### Dataset Generation (`dataset.py`)

The `generate_component_data()` function creates realistic electronic component data:

- **1000 components** with varied manufacturers (Murata, TDK, AVX, etc.)
- **Multiple component types**: Capacitors, Resistors, Inductors, Diodes, etc.
- **Realistic specifications**: Voltage ratings, capacitance values, temperature characteristics
- **Packaging information**: Tape & Reel, Bulk, Tube, etc.
- **Compliance data**: RoHS, REACH support flags

### Typesense Client Configuration (`variables.py`)

```python
TYPESENSE_HOST = "localhost"
TYPESENSE_API_KEY = "xyz"
TYPESENSE_PORT = 8108
TYPESENSE_PROTOCOL = "http"
```

## Natural Language Search

### Model Configuration (`create_nl_model.py`)

The NL search model is configured for electronic component search:

- **Model**: Google Gemini 2.0 Flash (free tier)
- **System Prompt**: Specialized for component engineering queries
- **Features**: Mathematical conversions, special character handling, multi-parameter queries

### Customizing the NL Model

You can modify the system prompt in `create_nl_model.py`:

```python
search_prompt = """
You are a component engineer who searches for electronic components.
While converting queries from natural language Do not use ranges fields from the schema. 
They're there just for the facets. Carefully analyse the query to see if multiple params are required.
Use accurate mathematical conversions when needed.
# ... rest of prompt
"""
```

### NL Search Features (`nl_search.py`)

- **Interactive queries**: Prompts for natural language input
- **Multi-field search**: Searches across name, description, manufacturer, specifications
- **Intelligent filtering**: Converts natural language to Typesense filters
- **Result formatting**: JSON output with search metadata

## Troubleshooting

### Common Issues

1. **Typesense server not starting**
   ```bash
   # Check if port 8108 is available
   lsof -i :8108
   
   # Try a different port
   typesense-server --data-dir=./data --api-key=xyz --enable-cors --listen-port=8109
   ```

2. **Connection refused errors**
   - Ensure Typesense server is running
   - Check the host and port in `variables.py`
   - Verify API key matches server configuration

3. **NL model creation fails**
   - Verify your `MODEL_API_KEY` is set in `variables.py`
   - Check internet connectivity for API calls
   - Ensure Typesense server is healthy before creating models

4. **Data import issues**
   - Check collection schema matches data structure
   - Verify all required fields are present
   - Check Typesense logs for detailed error messages

### Useful Commands

```bash
# Check Typesense health
curl http://localhost:8108/health

# List collections
curl -H "X-TYPESENSE-API-KEY: xyz" http://localhost:8108/collections

# Check specific collection
curl -H "X-TYPESENSE-API-KEY: xyz" http://localhost:8108/collections/components
```

## Next Steps

- **Customize the schema** for your specific use case
- **Add more data sources** beyond the sample dataset
- **Implement faceted search** with the provided facet fields
- **Build a web interface** using the Typesense JavaScript client
- **Add more sophisticated NL queries** for complex component searches

## Resources

- [Typesense Documentation](https://typesense.org/docs/)
- [Typesense Python Client](https://github.com/typesense/typesense-python)
- [Natural Language Search Guide](https://typesense.org/docs/guide/natural-language-search.html)
- [Collection Schema Reference](https://typesense.org/docs/guide/collection-schema.html)

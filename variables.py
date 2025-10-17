import typesense

TYPESENSE_HOST = "localhost"
TYPESENSE_API_KEY = "xyz"
TYPESENSE_PORT = 8108
TYPESENSE_PROTOCOL = "http"
base_url = f"{TYPESENSE_PROTOCOL}://{TYPESENSE_HOST}:{TYPESENSE_PORT}"
# MODEL_API_KEY = <add your model api key here>

client = typesense.Client(
    {
        "nodes": [{"host": TYPESENSE_HOST, "port": TYPESENSE_PORT, "protocol": TYPESENSE_PROTOCOL}],
        "api_key": TYPESENSE_API_KEY,
    }
)

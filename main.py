from schema import COMPONENTS_SCHEMA
from dataset import generate_component_data
from variables import client
import json


def create_collection():
    try:
        client.collections["components"].delete()
        print("Found and deleted existing 'components' collection.")
    except Exception:
        pass  # Collection didn't exist, which is fine
    client.collections.create(COMPONENTS_SCHEMA)


def ingest_data():
    components_dataset = generate_component_data()
    print(f"Ingesting {len(components_dataset)} components")
    client.collections["components"].documents.import_(components_dataset, {"action": "create"})


def search_basic():
    search_parameters = {"q": "Murata", "query_by": "searchable_content", "per_page": 10, "facet_by": "manufacturer_name, packages"}
    result = client.collections["components"].documents.search(search_parameters)
    print(json.dumps(result, indent=2))


def search_with_filter():
    search_parameters = {"q": "*", "query_by": "", "filter_by": "rated_voltage:>=10 && rated_voltage:<50", "per_page": 10, "facet_by": "manufacturer_name"}
    result = client.collections["components"].documents.search(search_parameters)
    print(json.dumps(result, indent=2))


create_collection()
ingest_data()
# search_basic()
# search_with_filter()


from variables import *
import requests
import json

def nl_search(per_page=20, page=1, model_id="gemini-components", filter_by=None):
    """
    Perform Natural Language Search using Typesense NLS with Gemini model.
    Uses direct HTTP requests since the Python client doesn't support NLS yet.

    Args:
        query (str): Natural language search query
        per_page (int): Number of results per page
        page (int): Page number (1-based)
        model_id (str): ID of the NL search model to use

    Returns:
        Dict containing search results and metadata
    """
    if not client.operations.is_healthy():
        raise Exception("Typesense is not healthy. Cannot perform NL search.")

    try:
        # Get Typesense connection details from environment variables
        typesense_api_key = TYPESENSE_API_KEY

        api_key = typesense_api_key
        query = input("Enter your query: ")

        # Perform NL search using direct HTTP request
        search_params = {
            "q": query,
            "nl_query": "true",  # Enable natural language processing
            "nl_model_id": model_id,  # Use our model
            "query_by": "searchable_content,name,part_number,description,manufacturer_name,capacitance_text,voltage_text,temperature_characteristic",

            "sort_by": "_text_match:desc,created_at:desc",
            "per_page": per_page,
            "page": page,
            # "facet_by": "manufacturer_name,status,kind,capacitance_range,voltage_range,size_category,compliance_standards,temperature_characteristic,has_multiple_packages, packages.packaging_type",
            # "highlight_full_fields": "searchable_content,name,part_number,description,packages_searchable_content",
            # "num_typos": 1,
            # "typo_tokens_threshold": 1,
        }
        if filter_by:
            search_params["filter_by"] = filter_by

        response = requests.get(
            f"{base_url}/collections/components/documents/search",
            headers={
                "X-TYPESENSE-API-KEY": api_key,
                "Content-Type": "application/json",
            },
            params=search_params,
            timeout=30,
        )

        if response.status_code == 200:
            result = response.json()

            # Add metadata to distinguish from intelligent search
            result["search_metadata"] = {
                "strategy": "typesense_nls",
                "model_id": model_id,
                "nl_query": True,
            }
            print(json.dumps(result, indent=2))
        else:
            error_msg = f"HTTP {response.status_code}: {response.text}"
            print(f"Error in NL search: {error_msg}")
            raise Exception(error_msg)

    except requests.exceptions.RequestException as e:
        print(f"Network error in NL search: {str(e)}")
        return {
            "hits": [],
            "found": 0,
            "search_metadata": {
                "strategy": "typesense_nls_error",
                "error": f"Network error: {str(e)}",
            },
            "facet_counts": [],
        }
    except Exception as e:
        print(f"Error in NL search for query: {str(e)}")
        # Return empty result structure
        return {
            "hits": [],
            "found": 0,
            "search_metadata": {"strategy": "typesense_nls_error", "error": str(e)},
            "facet_counts": [],
        }
    
nl_search()
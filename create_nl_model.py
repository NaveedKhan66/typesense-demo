import requests
from variables import client, base_url
from variables import MODEL_API_KEY, TYPESENSE_API_KEY


search_prompt = """
You are a component engineer who searches for electronic components.
While converting queries from natural language Do not use ranges fields from the schema. They're there 
just for the facets. Carefully analyse the query to see if multiple params are required.
Use accurate mathametical conversions when needed.

When generating filter_by parameters, if a field value contains special characters like parentheses (), 
brackets [], braces {}, spaces, or hyphens within words, wrap the entire value in backticks for exact 
string matching. For example: temperature_characteristic:`C0G(EIA)` instead of temperature_characteristic:C0G(EIA).
This ensures proper parsing of values with special characters in Typesense filters. 
"""

def create_nl_search_model(
    model_id="gemini-components", model_name="google/gemini-2.0-flash-exp", url=None
):
    """
    Create a Natural Language Search model in Typesense using Gemini.
    Uses direct HTTP requests since the Python client doesn't support NLS yet.

    Args:
        model_id (str): Unique identifier for the NL model
        model_name (str): Gemini model name (using free tier model)
        url (str): URL of the model API (optional if using third-party)

    Returns:
        Dict containing creation result
    """
    if not client.operations.is_healthy():
        print("Typesense is not healthy. Cannot create NL search model.")
        return       
    try:
        model_api_key = MODEL_API_KEY

        if not model_api_key:
            raise Exception("MODEL_API_KEY not found in settings")

        # Get Typesense connection details from environment variables
        typesense_api_key = TYPESENSE_API_KEY

        api_key = typesense_api_key

        # Create the NL search model via direct HTTP request
        model_config = {
            "id": model_id,
            "model_name": model_name,
            "api_key": model_api_key,
            "max_bytes": 16000,
            "temperature": 0.0,
            "system_prompt": search_prompt,
        }
        if url is not None:
            model_config["url"] = url

        response = requests.post(
            f"{base_url}/nl_search_models",
            headers={
                "X-TYPESENSE-API-KEY": api_key,
                "Content-Type": "application/json",
            },
            json=model_config,
            timeout=30,
        )
        print("response: ", response)

        if response.status_code in [200, 201]:
            result = response.json()
            print(f"Created NL search model: {model_id}")
            return {
                "success": True,
                "message": f"NL search model '{model_id}' created successfully",
                "model": result,
            }
        elif response.status_code == 409:
            # Model already exists
            print(f"NL search model '{model_id}' already exists")
        else:
            error_msg = f"HTTP {response.status_code}: {response.text}"
            print(f"Error creating NL search model: {error_msg}")
            raise Exception(error_msg)

    except requests.exceptions.RequestException as e:
        print(f"Network error creating NL search model: {str(e)}")
        raise Exception(f"Network error: {str(e)}")
    except Exception as e:
        print(f"Error creating NL search model: {str(e)}")
        raise Exception(f"Failed to create NL search model: {str(e)}")


create_nl_search_model()

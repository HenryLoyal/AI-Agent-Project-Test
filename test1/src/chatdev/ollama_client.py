import requests
import logging
from requests.exceptions import RequestException

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OllamaClient:
    def __init__(self, base_url, api_endpoint, timeout):
        self.base_url = base_url
        self.api_endpoint = api_endpoint
        self.timeout = timeout

    def generate_response(self, prompt):
        api_url = f"{self.base_url}{self.api_endpoint}"
        payload = {
            "model": "mistral",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ]
        }
        try:
            response = requests.post(api_url, json=payload, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except RequestException as e:
            logger.error(f"Failed to connect to the Ollama API: {e}")
            raise

# Example usage
if __name__ == "__main__":
    # Load configuration
    import yaml
    with open('config/config.yaml', 'r') as file:
        config = yaml.safe_load(file)

    # Initialize Ollama client
    ollama_client = OllamaClient(
        base_url=config['ollama_client']['base_url'],
        api_endpoint="/api/chat",  # Updated endpoint
        timeout=config['ollama_client']['timeout']
    )

    # Example prompt
    prompt = "Explain the concept of artificial intelligence."
    response = ollama_client.generate_response(prompt)
    print(response)
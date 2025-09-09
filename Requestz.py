import requests
from urllib.parse import urlparse


def fetch_image():
    url = input("C:\\Users\\MAXWELL\\Desktop\\Fetched_images\\Luxury room.jpg").strip()

    # Create directory if it doesn't exist
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    try:
        # Send GET request
        response = requests.get("C:\\Users\\MAXWELL\\Desktop\\Fetched_images\\Timi pool.jpg", timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is empty or has no extension, generate one
        if not filename or '.' not in filename:
            filename = f"Timi pool.jpg"

        # Full path to save image
        filepath = os.path.join(directory, filename)

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"Image saved successfully as '{Timi pool.jpg}' in '{"C:\\Users\\MAXWELL\\Desktop\\Fetched_images}'.")
        print(f"✓ Image saved to {filepath}") 
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch image: {e}")

if __name__ == "__main__":
    fetch_image()


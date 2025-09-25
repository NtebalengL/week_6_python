import requests
import os
from urllib.parse import urlparse
import mimetypes
from datetime import datetime

def get_appropriate_extension(response, url):
    """
    Determine the appropriate file extension based on content type or URL
    """
    # Try to get extension from Content-Type header
    content_type = response.headers.get('content-type', '').lower()
    if content_type:
        extension = mimetypes.guess_extension(content_type.split(';')[0])
        if extension:
            return extension
    
    # Fall back to URL extension
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if '.' in filename:
        return os.path.splitext(filename)[1]
    
    # Default to .jpg if no extension found
    return '.jpg'

def generate_filename(url, response):
    """
    Generate an appropriate filename for the downloaded image
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    # If filename exists and has extension, use it
    if filename and '.' in filename:
        return filename
    
    # Generate filename with appropriate extension
    extension = get_appropriate_extension(response, url)
    
    if filename:
        # Use existing filename but add proper extension
        base_name = os.path.splitext(filename)[0]
        return f"{base_name}{extension}"
    else:
        # Generate timestamp-based filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"ubuntu_image_{timestamp}{extension}"

def validate_image_response(response):
    """
    Validate that the response contains image data
    """
    content_type = response.headers.get('content-type', '').lower()
    if not content_type.startswith('image/'):
        raise ValueError(f"URL does not point to an image. Content-Type: {content_type}")
    
    # Check if content is not empty
    if len(response.content) == 0:
        raise ValueError("Received empty image data")

def main():
    print(" Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("Embracing 'I am because we are' - connecting through shared resources\n")
    
    # Get URL from user
    while True:
        url = input("Please enter the image URL (or 'quit' to exit): ").strip()
        
        if url.lower() == 'quit':
            print("Thank you for using Ubuntu Image Fetcher. Ubuntu!")
            break
            
        if not url:
            print("Please enter a valid URL.\n")
            continue
            
        try:
            # Create directory if it doesn't exist
            os.makedirs("Fetched_Images", exist_ok=True)
            print(f"Ensuring Fetched_Images directory exists...")
            
            # Fetch the image with user agent to be respectful
            headers = {
                'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Educational Purpose)'
            }
            
            print(f" Connecting to the global community...")
            response = requests.get(url, timeout=10, headers=headers)
            response.raise_for_status()  # Raise exception for bad status codes
            
            # Validate that we received image data
            validate_image_response(response)
            
            # Generate appropriate filename
            filename = generate_filename(url, response)
            
            # Handle filename conflicts by adding number suffix
            filepath = os.path.join("Fetched_Images", filename)
            counter = 1
            base_name, extension = os.path.splitext(filename)
            
            while os.path.exists(filepath):
                new_filename = f"{base_name}_{counter}{extension}"
                filepath = os.path.join("Fetched_Images", new_filename)
                counter += 1
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            # Get file size for user feedback
            file_size = len(response.content)
            size_kb = file_size / 1024
            
            print(f" Successfully fetched: {os.path.basename(filepath)}")
            print(f" Image size: {size_kb:.1f} KB")
            print(f" Saved to: {filepath}")
            print(f" Connection strengthened. Community enriched.\n")
            
        except requests.exceptions.Timeout:
            print("  Connection timed out. The community resource may be slow to respond.")
            print("   In the spirit of Ubuntu, we respect that not all connections are immediate.\n")
            
        except requests.exceptions.ConnectionError:
            print(" Unable to establish connection. The resource may be unavailable.")
            print("   Ubuntu teaches us patience - perhaps try again later.\n")
            
        except requests.exceptions.HTTPError as e:
            print(f" HTTP Error {e.response.status_code}: {e}")
            print("   Respecting the community's boundaries and access rules.\n")
            
        except ValueError as e:
            print(f"  {e}")
            print("   Ubuntu reminds us to be mindful of what we collect.\n")
            
        except requests.exceptions.RequestException as e:
            print(f" Connection error: {e}")
            print("   Ubuntu teaches us resilience in the face of challenges.\n")
            
        except Exception as e:
            print(f" An unexpected error occurred: {e}")
            print("   In Ubuntu spirit, we learn from every experience.\n")
        
        # Ask if user wants to continue
        continue_choice = input("Would you like to fetch another image? (y/n): ").lower().strip()
        if continue_choice not in ['y', 'yes']:
            print("\nThank you for using Ubuntu Image Fetcher.")
            print("Remember: 'I am because we are' - we are all connected! ")
            break
        print()  # Add spacing for next iteration

if __name__ == "__main__":
    main()
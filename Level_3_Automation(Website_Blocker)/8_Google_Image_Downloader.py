import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver():
    # Setup Chrome options (Headless mode = runs without opening the UI window)
    options = webdriver.ChromeOptions()
    # Remove 'headless' if you want to see the browser working
    # options.add_argument("--headless") 
    
    # Automatically download and install the correct ChromeDriver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

def download_images(query, limit=5):
    driver = setup_driver()
    
    # URL for Google Images
    url = f"https://www.google.com/search?q={query}&tbm=isch"
    driver.get(url)
    
    # Wait for page to load
    print("System: Page loaded. Scrolling to load images...")
    driver.execute_script("window.scrollTo(0, 1000);")
    time.sleep(3) 

    # Find image elements (Thumbnail versions are safer to scrape)
    # Note: Google changes class names frequently, so we target the 'img' tag directly
    img_elements = driver.find_elements(By.CSS_SELECTOR, "img")
    
    # Create a folder for the query
    if not os.path.exists(query):
        os.makedirs(query)

    count = 0
    print(f"System: Found {len(img_elements)} potential images. Downloading top {limit}...")

    for img in img_elements:
        if count >= limit:
            break
            
        try:
            # Get image URL
            img_url = img.get_attribute("src")
            
            # Filter out empty or base64 (embedded) images if necessary
            if img_url and "http" in img_url:
                # Download logic
                img_data = requests.get(img_url).content
                
                # Save to file
                with open(f"{query}/image_{count+1}.jpg", "wb") as handler:
                    handler.write(img_data)
                
                print(f"Downloaded: image_{count+1}.jpg")
                count += 1
                
        except Exception as e:
            print(f"Error downloading image: {e}")

    driver.quit()
    print("--- Download Complete ---")

if __name__ == "__main__":
    user_query = input("What do you want to search for? (e.g., cats): ")
    download_images(user_query, limit=5)
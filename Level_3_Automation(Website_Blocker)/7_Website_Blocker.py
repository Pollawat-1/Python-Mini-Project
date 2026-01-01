import time
from datetime import datetime as dt
import platform

# Configuration
# Windows: r"C:\Windows\System32\drivers\etc\hosts"
# Mac/Linux: "/etc/hosts"
if platform.system() == "Windows":
    HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
else:
    HOSTS_PATH = "/etc/hosts"

REDIRECT_IP = "127.0.0.1"
WEBSITE_LIST = ["www.facebook.com", "facebook.com", "www.youtube.com", "youtube.com"]

def start_blocker(start_hour, end_hour):
    print(f"--- Website Blocker Started ---")
    print(f"Blocking sites between {start_hour}:00 and {end_hour}:00")
    print("Press Ctrl+C to stop.")

    while True:
        # Check current time
        current_time = dt.now()
        start_time = current_time.replace(hour=start_hour, minute=0, second=0, microsecond=0)
        end_time = current_time.replace(hour=end_hour, minute=0, second=0, microsecond=0)

        if start_time < current_time < end_time:
            # --- Working Hours: Block Sites ---
            print("Status: Working hours. Blocking access...", end="\r")
            
            with open(HOSTS_PATH, "r+") as file:
                content = file.read()
                for site in WEBSITE_LIST:
                    if site in content:
                        pass # Already blocked
                    else:
                        # Write the mapping (127.0.0.1 facebook.com)
                        file.write(f"{REDIRECT_IP} {site}\n")
        else:
            # --- Free Time: Unblock Sites ---
            print("Status: Free time. Access allowed.    ", end="\r")
            
            with open(HOSTS_PATH, "r+") as file:
                lines = file.readlines()
                file.seek(0) # Reset pointer to the top
                for line in lines:
                    # Write back lines only if they are NOT in our block list
                    if not any(site in line for site in WEBSITE_LIST):
                        file.write(line)
                file.truncate() # Delete any remaining old content

        # Check every 5 seconds
        time.sleep(5)

if __name__ == "__main__":
    # Example: Block from 8 AM to 11 PM
    # IMPORTANT: You must run this script as Administrator/Root
    try:
        start_blocker(8, 23)
    except PermissionError:
        print("\n[!] Error: Permission Denied.")
        print("Please run your terminal/IDE as Administrator (Windows) or use 'sudo' (Mac/Linux).")
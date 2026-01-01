import platform

def unblock_websites():
    # Determine the path based on OS
    if platform.system() == "Windows":
        HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
    else:
        HOSTS_PATH = "/etc/hosts"

    WEBSITE_LIST = ["www.facebook.com", "facebook.com", "www.youtube.com", "youtube.com"]

    print("--- System Unblocker ---")
    
    try:
        # Read the current file content
        with open(HOSTS_PATH, "r") as file:
            lines = file.readlines()

        # Write back ONLY the lines that are NOT in our block list
        with open(HOSTS_PATH, "w") as file:
            for line in lines:
                # If the line contains any of the blocked sites, skip it
                if not any(site in line for site in WEBSITE_LIST):
                    file.write(line)
        
        print("Success: All restrictions removed. You may need to restart your browser.")
        
    except PermissionError:
        print("Error: Permission Denied.")
        print("Run this script as Administrator (Windows) or 'sudo' (Mac/Linux).")

if __name__ == "__main__":
    unblock_websites()
import os
from moviepy.editor import ImageSequenceClip

def create_gif_from_folder(folder_name, output_file, fps=2):
    # Check if folder exists
    if not os.path.exists(folder_name):
        print(f"Error: Folder '{folder_name}' not found.")
        return

    # 1. Gather all image files
    # We filter for common image extensions
    valid_extensions = ('.jpg', '.jpeg', '.png')
    image_files = [
        os.path.join(folder_name, f) 
        for f in os.listdir(folder_name) 
        if f.lower().endswith(valid_extensions)
    ]
    
    # Sort files to ensure the GIF plays in order
    image_files.sort()

    if not image_files:
        print("Error: No images found in the folder.")
        return

    print(f"System: Found {len(image_files)} images. Processing...")

    try:
        # 2. Create the clip
        clip = ImageSequenceClip(image_files, fps=fps)
        
        # 3. Write output file
        # verbose=False reduces console clutter
        clip.write_gif(output_file, fps=fps, verbose=True)
        
        print(f"\nSuccess! GIF saved as '{output_file}'")
        
    except Exception as e:
        print(f"Error creating GIF: {e}")

if __name__ == "__main__":
    print("--- GIF Creator ---")
    
    folder_input = input("Enter folder name containing images: ").strip()
    output_name = input("Enter output filename (e.g., animation.gif): ").strip()
    
    # Auto-fix: Append .gif if missing
    if not output_name.lower().endswith(".gif"):
        output_name += ".gif"
        print(f"System: Extension added. Saving to '{output_name}'")
    
    create_gif_from_folder(folder_input, output_name, fps=2)
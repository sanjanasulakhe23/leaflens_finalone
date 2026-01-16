from PIL import Image, ImageDraw
import os

def create_launcher_icon():
    # Create different sizes for different densities
    sizes = {
        'mipmap-mdpi': 48,
        'mipmap-hdpi': 72,
        'mipmap-xhdpi': 96,
        'mipmap-xxhdpi': 144,
        'mipmap-xxxhdpi': 192
    }
    
    for folder, size in sizes.items():
        # Create a simple green circle with a leaf icon
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw green circle background
        margin = size // 10
        draw.ellipse([margin, margin, size-margin, size-margin], 
                    fill=(76, 175, 80, 255))  # Material Green
        
        # Draw simple leaf shape
        leaf_margin = size // 4
        draw.ellipse([leaf_margin, leaf_margin, size-leaf_margin, size-leaf_margin], 
                    fill=(255, 255, 255, 255))  # White leaf
        
        # Save the icon
        folder_path = f'android/app/src/main/res/{folder}'
        os.makedirs(folder_path, exist_ok=True)
        img.save(f'{folder_path}/ic_launcher.png')
        
    print("Launcher icons created successfully!")

if __name__ == "__main__":
    create_launcher_icon()

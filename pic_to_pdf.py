import os
from PIL import Image

def images_to_grayscale_pdf(input_folder, output_pdf_path):
    image_files = [f for f in os.listdir(input_folder)
                   if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff'))]
    
    image_files.sort()  # Sort alphabetically, modify if needed

    grayscale_images = []

    for filename in image_files:
        path = os.path.join(input_folder, filename)
        img = Image.open(path).convert('L')  # Convert to grayscale ('L' mode)
        grayscale_images.append(img.convert('RGB'))  # Convert to RGB for PDF compatibility

    if grayscale_images:
        grayscale_images[0].save(output_pdf_path,
                                 save_all=True,
                                 append_images=grayscale_images[1:])
        print(f"PDF created successfully: {output_pdf_path}")
    else:
        print("No valid image files found.")

output_pdf = 'merged.pdf'
images_to_grayscale_pdf(".", output_pdf)

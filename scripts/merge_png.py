import os

from PIL import Image


from dotenv import load_dotenv

load_dotenv()

def convert_pngs_to_pdf(target_dir, output_pdf_name):
    if not target_dir:
        print("Error: SCREENSHOTS_DIR environment variable is not set.")
        return

    # 1. create a list of PNG files in the specified directory and sort them by creation time
    try:
        files = [f for f in os.listdir(target_dir) if f.lower().endswith(".png")]
    except FileNotFoundError:
        print(f"Error: The directory '{target_dir}' does not exist.")
        return

    if not files:
        print(f"No PNG files found in {target_dir}.")
        return

    # sort files by creation time
    files.sort(key=lambda x: os.path.getctime(os.path.join(target_dir, x)))

    # 2. load images and convert to RGB
    processed_images = []
    for filename in files:
        path = os.path.join(target_dir, filename)
        img = Image.open(path)
        processed_images.append(img.convert("RGB"))

    # 3. save as a single PDF
    if processed_images:
        first_image = processed_images[0]
        other_images = processed_images[1:]

        first_image.save(output_pdf_name, save_all=True, append_images=other_images)
        print(f"PDF created: {output_pdf_name} (Total {len(processed_images)} pages)")


# --- Configuration ---
target_directory = os.getenv("SCREENSHOTS_DIR")

if __name__ == "__main__":
    if target_directory:
        output_filename = os.path.join(target_directory, "merged.pdf")
        convert_pngs_to_pdf(target_directory, output_filename)
    else:
        print("Error: SCREENSHOTS_DIR environment variable is not set.")

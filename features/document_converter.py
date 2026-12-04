
from pathlib import Path


def images_to_pdf(image_paths, output_path):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow is not installed.")
        print("Install it using: pip install Pillow")
        return False

    if not image_paths:
        print("No images supplied.")
        return False

    images = []

    try:
        for image_path in image_paths:
            path = Path(image_path)

            if not path.is_file():
                print(f"Image not found: {path}")
                return False

            with Image.open(path) as image:
                images.append(image.convert("RGB"))

        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        images[0].save(
            output,
            save_all=True,
            append_images=images[1:]
        )

        print(f"PDF created successfully: {output}")
        return True

    except Exception as error:
        print(f"Conversion failed: {error}")
        return False

    finally:
        for image in images:
            image.close()


if __name__ == "__main__":
    print("Document Converter is ready!")
    print("Supports converting one or more images into a PDF.")

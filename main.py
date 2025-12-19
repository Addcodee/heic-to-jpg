import sys
from pathlib import Path
from pillow_heif import register_heif_opener
from PIL import Image

register_heif_opener()


def convert_heic_to_jpeg(input_path: str, output_path: str = None, quality: int = 85):
    input_file = Path(input_path)

    if not input_file.exists():
        print(f"Error: File {input_path} not found")
        return False

    if not input_file.suffix.lower() in ['.heic', '.heif']:
        print(f"Error: File {input_path} is not a HEIC/HEIF file")
        return False

    if output_path is None:
        output_path = input_file.with_suffix('.jpg')
    else:
        output_path = Path(output_path)

    try:
        image = Image.open(input_file)

        icc_profile = image.info.get('icc_profile')
        exif_data = image.info.get('exif')

        save_kwargs = {
            'format': 'JPEG',
            'quality': quality,
            'optimize': False,
            'subsampling': 0
        }

        if icc_profile:
            save_kwargs['icc_profile'] = icc_profile

        if exif_data:
            save_kwargs['exif'] = exif_data

        image.save(output_path, **save_kwargs)
        print(f"Successfully converted: {input_file} -> {output_path}")
        return True
    except Exception as e:
        print(f"Error converting {input_file}: {e}")
        return False


def convert_folder(folder_path: str, output_folder: str = None, quality: int = 85):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print(f"Error: Folder {folder_path} not found")
        return

    heic_files = list(folder.glob('*.heic')) + list(folder.glob('*.HEIC')) + \
                 list(folder.glob('*.heif')) + list(folder.glob('*.HEIF'))

    if not heic_files:
        print(f"No HEIC/HEIF files found in {folder_path}")
        return

    if output_folder:
        output_dir = Path(output_folder)
        output_dir.mkdir(parents=True, exist_ok=True)
    else:
        output_dir = folder

    print(f"Found {len(heic_files)} HEIC/HEIF files")

    success_count = 0
    for heic_file in heic_files:
        output_path = output_dir / heic_file.with_suffix('.jpg').name
        if convert_heic_to_jpeg(str(heic_file), str(output_path), quality):
            success_count += 1

    print(f"\nConversion complete: {success_count}/{len(heic_files)} files converted successfully")


def main():
    script_dir = Path(__file__).parent
    input_folder = script_dir / "input"
    output_folder = script_dir / "output"

    if not input_folder.exists():
        print(f"Error: Input folder not found at {input_folder}")
        print("Please create an 'input' folder and place your HEIC files there")
        return

    output_folder.mkdir(exist_ok=True)

    print(f"Converting HEIC files from: {input_folder}")
    print(f"Saving JPEG files to: {output_folder}")
    print("-" * 50)

    convert_folder(str(input_folder), str(output_folder))


if __name__ == "__main__":
    main()

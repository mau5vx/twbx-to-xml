import zipfile
import shutil
import os
import sys

def process_twbx(file_path):
    # Check if the file exists
    if not os.path.isfile(file_path):
        print(f"File not found: {file_path}")
        return

    # Ensure it's a .twbx file
    if not file_path.lower().endswith('.twbx'):
        print("Please provide a .twbx file.")
        return

    # Step 1: Rename to .zip
    zip_path = file_path[:-5] + '.zip'
    os.rename(file_path, zip_path)
    print(f"Renamed .twbx to .zip: {zip_path}")

    # Step 2: Extract everything
    extract_dir = file_path[:-5] + '_extracted'
    os.makedirs(extract_dir, exist_ok=True)
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)
    print(f"Extracted contents to: {extract_dir}")

    # Step 3: Find the .twb file inside
    twb_file = None
    for root, dirs, files in os.walk(extract_dir):
        for f in files:
            if f.lower().endswith('.twb'):
                twb_file = os.path.join(root, f)
                break
        if twb_file:
            break

    if not twb_file:
        print("No .twb file found inside the extracted contents.")
        return

    print(f"Found .twb file: {twb_file}")

    # Step 4: Copy .twb file and rename the copy to .xml
    xml_file = twb_file + '.xml'
    shutil.copy(twb_file, xml_file)
    print(f"Copied .twb to .xml: {xml_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Drag and drop a .twbx file onto this script.")
    else:
        file_path = sys.argv[1]
        process_twbx(file_path)

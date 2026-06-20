#!/usr/bin/env python3
# Generate a python script which will run 'markitdown path-to-file.pdf -o document.md' command but getting all batch files of a folder path
# added in arguments
import os
import subprocess
import sys

def convert_pdfs_to_markdown(folder_path, output_folder_path):
    # Check if the provided folder path exists
    if not os.path.isdir(folder_path):
        print(f"The folder path '{folder_path}' does not exist.")
        return

    # Create the output folder if it does not exist
    os.makedirs(output_folder_path, exist_ok=True)

    # Iterate through all files in the folder
    for filename in os.listdir(folder_path):
        # Check if the file is a PDF
        if filename.endswith('.pdf'):
            pdf_path = os.path.join(folder_path, filename)
            markdown_filename = os.path.splitext(filename)[0] + '.md'
            markdown_path = os.path.join(output_folder_path, markdown_filename)

            # Run markitdown through the current Python interpreter
            command = [sys.executable, '-m', 'markitdown', pdf_path, '-o', markdown_path]
            try:
                subprocess.run(command, check=True)
                print(f"Converted '{pdf_path}' to '{markdown_path}'")
            except subprocess.CalledProcessError as e:
                print(f"Error converting '{pdf_path}': {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python run.py <input-folder-path> <output-folder-path>")
        sys.exit(1)

    folder_path = sys.argv[1]
    output_folder_path = sys.argv[2]
    convert_pdfs_to_markdown(folder_path, output_folder_path)
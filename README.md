# Resume Boilerplate Generator

This project is a Python script that generates a clean, professional PDF resume using the `fpdf` library. It serves as a boilerplate template with Lorem Ipsum placeholders, ready for you to customize with your own information.

## Features

- **PDF Generation**: Programmatic creation of PDF documents.
- **Structured Layout**: Includes sections for Header, Professional Summary, Experience, Projects, Education, and Skills.
- **Hyperlinks**: Supports clickable links for email, GitHub, and LinkedIn.
- **Automatic Formatting**: Handles bullet points, bold text, and page breaks automatically.

## Prerequisites

- Python 3.x
- `fpdf` library

## Installation

1. Install the required Python package:

   ```bash
   pip install fpdf
   ```

   Would also recommend the vscode-pdf extension by tomoki1207

## Usage

1. Run the script:

   ```bash
   python script.py
   ```

2. The script will generate a PDF file in the same directory.

## Customization

Open `script.py` and replace the placeholder strings (Lorem Ipsum) and generic contact details with your actual resume content. You can also modify the `pdf_output_path` variable at the end of the file to change the output filename.

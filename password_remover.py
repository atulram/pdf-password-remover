import pypdf
import argparse
import getpass
import os
import sys

def remove_pdf_password(input_path, output_path, password):
    """
    Remove password protection from a PDF file.
    
    Args:
        input_path (str): Path to the password-protected PDF
        output_path (str): Path where the unprotected PDF will be saved
        password (str): The password for the protected PDF
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Open the password-protected PDF
        with open(input_path, 'rb') as file:
            pdf_reader = pypdf.PdfReader(file)
            
            # Check if the PDF is encrypted
            if pdf_reader.is_encrypted:
                # Try to decrypt with the provided password
                if pdf_reader.decrypt(password):
                    print(f"Successfully decrypted {input_path}")
                else:
                    print("Failed to decrypt PDF. Incorrect password.")
                    return False
            else:
                print("PDF is not password protected.")
            
            # Create a PDF writer object
            pdf_writer = pypdf.PdfWriter()
            
            # Add all pages to the writer
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                pdf_writer.add_page(page)
            
            # Write the unprotected PDF
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            print(f"Password protection removed. Saved as: {output_path}")
            return True
            
    except Exception as e:
        print(f"Error processing PDF: {str(e)}")
        return False

def build_parser():
    parser = argparse.ArgumentParser(
        prog="password_remover.py",
        description="Remove password protection from a PDF file.",
        epilog=(
            "Examples:\n"
            "  python password_remover.py protected.pdf unprotected.pdf -p mypassword\n"
            "  python password_remover.py protected.pdf unprotected.pdf\n"
            "      (you will be prompted for the password securely)"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "input_pdf",
        help="Path to the password-protected input PDF.",
    )
    parser.add_argument(
        "output_pdf",
        help="Path where the unprotected PDF will be saved.",
    )
    parser.add_argument(
        "-p",
        "--password",
        help="Password for the protected PDF. If omitted, you will be prompted.",
    )
    parser.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="Overwrite the output file if it already exists.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 1.0.0",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    # Check if input file exists
    if not os.path.exists(args.input_pdf):
        print(f"Error: Input file '{args.input_pdf}' not found.")
        return 1

    # Avoid clobbering an existing output file unless --force is given
    if os.path.exists(args.output_pdf) and not args.force:
        print(
            f"Error: Output file '{args.output_pdf}' already exists. "
            "Use -f/--force to overwrite."
        )
        return 1

    # Prompt for the password if it was not provided on the command line
    password = args.password
    if password is None:
        password = getpass.getpass("Enter PDF password: ")

    # Remove password protection
    success = remove_pdf_password(args.input_pdf, args.output_pdf, password)

    if success:
        print("Password removal completed successfully!")
        return 0
    else:
        print("Failed to remove password protection.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
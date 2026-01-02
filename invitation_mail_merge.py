#!/usr/bin/env python3
"""
Invitation Mail Merge Script
Generates personalized PDF invitations from an Inkscape SVG template.

Usage:
    python invitation_mail_merge.py template.svg guests.csv
    python invitation_mail_merge.py -t template.svg -c guests.csv
    python invitation_mail_merge.py --template template.svg --csv guests.csv

Requirements:
    - Python 3.6+
    - Inkscape installed and accessible from command line
    - CSV file with guest data
    - SVG template with placeholders
"""

import argparse
import csv
import subprocess
import os
import sys
from pathlib import Path


def read_guest_list(csv_file):
    """Read guest data from CSV file."""
    guests = []
    try:
        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                guests.append(row)
        print(f"✓ Loaded {len(guests)} guests from {csv_file}")
        return guests
    except FileNotFoundError:
        print(f"✗ Error: Could not find {csv_file}")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error reading CSV: {e}")
        sys.exit(1)


def generate_personalized_svg(template_file, guest_data, output_file):
    """Create a personalized SVG by replacing placeholders."""
    try:
        # Read the template SVG
        with open(template_file, "r", encoding="utf-8") as f:
            svg_content = f.read()

        # Replace placeholders with guest data
        for key, value in guest_data.items():
            placeholder = f"{{{{{key}}}}}"  # Creates {{KEY}}
            svg_content = svg_content.replace(
                placeholder, str(value).strip().strip('"')
            )

        # Write the personalized SVG
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(svg_content)

        return True
    except Exception as e:
        print(f"✗ Error creating SVG for {output_file}: {e}")
        return False


def svg_to_pdf(svg_file, pdf_file):
    """Convert SVG to PDF using Inkscape command line."""
    try:
        # Inkscape command for conversion
        cmd = [
            "inkscape",
            svg_file,
            "--export-filename=" + pdf_file,
            "--export-type=pdf",
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            return True
        else:
            print(f"✗ Inkscape error: {result.stderr}")
            return False
    except FileNotFoundError:
        print(
            "✗ Error: Inkscape not found. Please install Inkscape and ensure it's in your PATH."
        )
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error converting to PDF: {e}")
        return False


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Generate personalized PDF invitations from an Inkscape SVG template.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s template.svg guests.csv
  %(prog)s -t invitation_template.svg -c guests.csv
  %(prog)s --template template.svg --csv guests.csv --output my_invitations
        """,
    )

    parser.add_argument(
        "template",
        nargs="?",
        default="invitation_template.svg",
        help="SVG template file with placeholders (default: invitation_template.svg)",
    )
    parser.add_argument(
        "csv",
        nargs="?",
        default="guests.csv",
        help="CSV file with guest data (default: guests.csv)",
    )
    parser.add_argument(
        "-t",
        "--template",
        dest="template_flag",
        help="SVG template file (alternative to positional argument)",
    )
    parser.add_argument(
        "-c",
        "--csv",
        dest="csv_flag",
        help="CSV file with guest data (alternative to positional argument)",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="output_invitations",
        help="Output directory for generated PDFs (default: output_invitations)",
    )

    args = parser.parse_args()

    # Determine which values to use (flags take precedence over positional)
    TEMPLATE_SVG = args.template_flag if args.template_flag else args.template
    GUEST_CSV = args.csv_flag if args.csv_flag else args.csv
    OUTPUT_DIR = args.output

    print("=" * 60)
    print("Invitation Mail Merge - SVG to PDF Generator")
    print("=" * 60)

    # Check if template exists
    if not os.path.exists(TEMPLATE_SVG):
        print(f"\n✗ Error: Template file '{TEMPLATE_SVG}' not found!")
        print("\nPlease:")
        print("1. Save your Inkscape file as an SVG template")
        print("2. Make sure it contains placeholders like {{NAME}} and {{PRONOUNS}}")
        sys.exit(1)

    # Check if CSV exists
    if not os.path.exists(GUEST_CSV):
        print(f"\n✗ Error: Guest list '{GUEST_CSV}' not found!")
        print("\nPlease create a CSV file with columns like:")
        print("NAME,PRONOUNS")
        print("Alice Smith,she/her")
        print("Bob Jones,he/him")
        sys.exit(1)

    # Create output directory
    Path(OUTPUT_DIR).mkdir(exist_ok=True)
    print(f"✓ Output directory: {OUTPUT_DIR}/")

    # Read guest list
    guests = read_guest_list(GUEST_CSV)

    # Process each guest
    print(f"\nGenerating {len(guests)} invitations...")
    print("-" * 60)

    success_count = 0
    for i, guest in enumerate(guests, 1):
        # Create a safe filename from the first column value
        first_value = next(iter(guest.values()), f"guest_{i}")
        safe_name = "".join(
            c if c.isalnum() or c in (" ", "-", "_") else "_" for c in first_value
        )
        safe_name = safe_name.replace(" ", "_")

        svg_file = os.path.join(OUTPUT_DIR, f"{safe_name}.svg")
        pdf_file = os.path.join(OUTPUT_DIR, f"{safe_name}.pdf")

        print(f"[{i}/{len(guests)}] Processing: {first_value}...", end=" ")

        # Generate personalized SVG
        if generate_personalized_svg(TEMPLATE_SVG, guest, svg_file):
            # Convert to PDF
            if svg_to_pdf(svg_file, pdf_file):
                # Remove temporary SVG file
                os.remove(svg_file)
                print("✓")
                success_count += 1
            else:
                print("✗ (PDF conversion failed)")
        else:
            print("✗ (SVG generation failed)")

    # Summary
    print("-" * 60)
    print(f"\n✓ Complete! Generated {success_count}/{len(guests)} PDFs")
    print(f"✓ Files saved to: {OUTPUT_DIR}/")
    print("\nDone!")


if __name__ == "__main__":
    main()

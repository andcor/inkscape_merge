# Invitation Mail Merge - Setup Instructions

This script automates creating personalized PDF invitations from your Inkscape template.

## Prerequisites

1. **Python 3.6 or higher** - Check with: `python3 --version`
2. **Inkscape installed** - The script uses Inkscape's command-line tools
   - Download from: https://inkscape.org/release/
   - Make sure `inkscape` command works in your terminal

## Setup Steps

### 1. Prepare Your Inkscape Template

1. Open your invitation in Inkscape
2. In the text field where you want names/pronouns to appear, use placeholders:
   - Type `{{NAME}}` where the person's name should go
   - Type `{{PRONOUNS}}` where pronouns should go
   
   **Example text field content:**
   ```
   You are cordially invited!
   
   Dear {{NAME}} ({{PRONOUNS}}),
   
   Please join us for...
   ```

3. Save the file as: **`invitation_template.svg`**
   - File → Save As → Plain SVG
   - Name it exactly: `invitation_template.svg`

### 2. Create Your Guest List

1. Create a CSV file named: **`guests.csv`**
2. The first row must have column headers that match your placeholders
3. Each following row is one guest

**Example `guests.csv`:**
```csv
NAME,PRONOUNS
Alice Johnson,she/her
Bob Smith,he/him
Charlie Davis,they/them
Diana & Sam,she/her & he/him
```

**Important Notes:**
- Column names must match the placeholders (without the `{{}}`)
- You can add more columns if you have more placeholders in your template
- Names with special characters are fine
- For couples, you can write both names in one cell

### 3. Organize Your Files

Put these files in the same folder:
```
your-folder/
  ├── invitation_mail_merge.py
  ├── invitation_template.svg
  └── guests.csv
```

## Running the Script

1. Open a terminal/command prompt
2. Navigate to your folder:
   ```bash
   cd path/to/your-folder
   ```

3. Run the script using one of these methods:

   **Basic usage (with default filenames):**
   ```bash
   python3 invitation_mail_merge.py
   ```
   Uses `invitation_template.svg` and `guests.csv` by default.

   **Specify template and CSV files:**
   ```bash
   python3 invitation_mail_merge.py my_template.svg my_guests.csv
   ```

   **Using named arguments:**
   ```bash
   python3 invitation_mail_merge.py -t my_template.svg -c my_guests.csv
   ```
   or
   ```bash
   python3 invitation_mail_merge.py --template my_template.svg --csv my_guests.csv
   ```

   **Custom output directory:**
   ```bash
   python3 invitation_mail_merge.py -t template.svg -c guests.csv -o my_pdfs
   ```

   **View all options:**
   ```bash
   python3 invitation_mail_merge.py --help
   ```

4. The script will create the output folder with all your PDFs!

## Output

- Each guest gets their own PDF named after their name
- PDFs are saved in the `output_invitations/` folder
- Special characters in names are converted to underscores for filenames

## Troubleshooting

**"Inkscape not found" error:**
- Make sure Inkscape is installed
- Try running `inkscape --version` in your terminal
- On Windows, you may need to add Inkscape to your PATH

**"Template file not found" error:**
- Make sure your SVG file exists in the specified location
- If using default behavior, name it `invitation_template.svg` in the same folder as the script
- Or specify the correct path using `-t` or `--template` arguments

**Placeholders not being replaced:**
- Check that your placeholders use double curly braces: `{{NAME}}`
- Column names in CSV must match placeholder names exactly (case-sensitive)

**PDF looks wrong:**
- The script preserves all formatting from your Inkscape file
- Only the placeholder text is replaced
- Try opening the SVG in Inkscape to verify the template looks correct

## Command Line Options

The script supports flexible command-line arguments:

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `template` | | SVG template file (positional) | `invitation_template.svg` |
| `csv` | | Guest CSV file (positional) | `guests.csv` |
| `--template` | `-t` | SVG template file (named) | - |
| `--csv` | `-c` | Guest CSV file (named) | - |
| `--output` | `-o` | Output directory | `output_invitations` |
| `--help` | `-h` | Show help message | - |

**Examples:**
```bash
# Use defaults
python3 invitation_mail_merge.py

# Specify files as positional arguments
python3 invitation_mail_merge.py wedding_invite.svg guest_list.csv

# Use named arguments
python3 invitation_mail_merge.py --template party.svg --csv attendees.csv

# Custom output directory
python3 invitation_mail_merge.py -t invite.svg -c guests.csv -o party_invites

# Mix positional and named (named takes precedence)
python3 invitation_mail_merge.py default.svg default.csv -t custom.svg
```

## Advanced Customization

### Using Different Column Names

If your CSV has different column names, just use those in your placeholders:

**CSV:**
```csv
GUEST_NAME,PREFERRED_PRONOUNS,TABLE_NUMBER
Alice,she/her,5
```

**Template text:**
```
Dear {{GUEST_NAME}} ({{PREFERRED_PRONOUNS}}),
You are seated at table {{TABLE_NUMBER}}.
```

## Questions?

The script includes error messages to help diagnose issues. Read them carefully!

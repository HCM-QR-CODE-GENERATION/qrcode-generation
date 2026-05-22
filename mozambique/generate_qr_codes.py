import pandas as pd

# Function to generate codes in the specified format
def generate_codes(start, end):
    """
    Generate codes from start to end in the format 25-01-0000001 to 25-01-1000000
    """
    codes = [f"25-01-{str(i).zfill(7)}" for i in range(start, end + 1)]
    return codes

# Function to save codes to .xlsx files
def save_codes_to_files(total_codes, codes_per_file):
    """
    Generate and save codes to multiple .xlsx files with a given limit per file.

    :param total_codes: Total number of codes to generate
    :param codes_per_file: Maximum number of codes per file
    """
    start = 1
    end = total_codes

    for file_num, i in enumerate(range(start, end + 1, codes_per_file), start=1):
        # Determine the range for the current file
        file_start = i
        file_end = min(i + codes_per_file - 1, end)

        # Generate the codes for the current range
        codes = generate_codes(file_start, file_end)

        # Create a DataFrame and save to Excel
        df = pd.DataFrame({"code": codes})
        filename = f"codes_file_{file_num}.xlsx"
        df.to_excel(filename, index=False, engine='openpyxl')

        print(f"File {filename} saved with codes {file_start} to {file_end}")

if __name__ == "__main__":
    TOTAL_CODES = 1000000  # Total number of codes to generate
    CODES_PER_FILE = 100000  # Maximum codes per file

    save_codes_to_files(TOTAL_CODES, CODES_PER_FILE)

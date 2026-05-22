import csv
import os
from openpyxl import Workbook

def format_voucher_number(number):
    """
    Formats a six-digit number into the format XX-XX-XX.
    """
    num_str = str(number).zfill(6)
    return f"{num_str[:2]}-{num_str[2:4]}-{num_str[4:]}"

def generate_vouchers(input_csv, output_dir, max_vouchers_per_file=100000):
    """
    Generates voucher codes from the input CSV and writes them to CSV files in the specified directory.
    
    Parameters:
        input_csv (str): Path to the input CSV file.
        output_dir (str): Directory to save the output CSV files.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with open(input_csv, mode='r') as infile:
        reader = csv.reader(infile)
        header = next(reader)  # Skip the header row

        for row in reader:
            year = row[0]  # Year (index 0)
            phase = row[1]  # Phase (index 1)
            district_code = row[2]  # District Code (index 2)
            start = 1  # Start voucher number (index 3)
            total_vouchers = int(row[4].replace(',', ''))  # Total vouchers (index 5)

            voucher_base = f"{year}-{phase.zfill(2)}-{district_code.zfill(2)}"
            vouchers = (
                f"{voucher_base}-{format_voucher_number(i)}"
                for i in range(start, start + total_vouchers)
            )

            # Create and save vouchers in chunks of max_vouchers_per_file
            file_count = 1
            count = 0
            wb = Workbook()
            ws = wb.active
            ws.title = "codes"
            
            # Write the header row
            ws.append(["code"])

            for voucher in vouchers:
                ws.append([voucher])
                count += 1

                # If the count reaches the max per file, save the current workbook and create a new one
                if count == max_vouchers_per_file:
                    output_file = os.path.join(output_dir, f"vouchers_{year}_phase{phase}_district{district_code}_part{file_count}.xlsx")
                    wb.save(output_file)
                    print(f"Generated {output_file}")

                    # Reset for the next file
                    file_count += 1
                    count = 0
                    wb = Workbook()  # Create a new workbook for the next set of vouchers
                    ws = wb.active
                    ws.title = "Voucher Codes"
                    ws.append(["Voucher Code"])  # Header for the new file

            # Save any remaining vouchers that didn't fill a full file
            if count > 0:
                output_file = os.path.join(output_dir, f"vouchers_{year}_phase{phase}_district{district_code}_part{file_count}.xlsx")
                wb.save(output_file)
                print(f"Generated {output_file}")

    print(f"Voucher generation complete. Files saved in {output_dir}")

# Input and output details
input_csv_path = "input.csv"  # Replace with your input CSV file path
output_directory = "output_vouchers"  # Replace with your desired output directory

# Run the voucher generation
generate_vouchers(input_csv_path, output_directory)

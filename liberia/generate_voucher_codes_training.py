import random
from openpyxl import Workbook

def generate_serial_id(year, num_coupons):
    serial_ids = []
    box_ref = 99
    shrink_ref = 99
    booklet_ref = 1
    unit_voucher = 1
    for _ in range(num_coupons):
        if unit_voucher > 100:
            unit_voucher = 1
            booklet_ref += 1
            if booklet_ref > 9:
                booklet_ref = 1
                shrink_ref += 1
                if shrink_ref > 99:
                    shrink_ref = 1
                    box_ref += 1
                    if box_ref > 99:
                        raise ValueError("Number of coupons exceeds maximum limit")
        box_str = str(box_ref).zfill(2)
        shrink_str = str(shrink_ref).zfill(2)
        booklet_str = str(booklet_ref)
        unit_str = str(unit_voucher).zfill(3)
        randomized_chars = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        serial_id = f"{year}-{box_str}-{shrink_str}-{booklet_str}-{unit_str}-{randomized_chars}"
        serial_ids.append(serial_id)
        unit_voucher += 1
    return serial_ids

if __name__ == "__main__":
    year = 2024
    num_coupons = 300
    max_rows_per_file = 100000  # Maximum number of rows per sheet in Excel
    
    # Generate serial IDs
    serial_ids = generate_serial_id(year, num_coupons)
    
    # Calculate the number of files needed
    num_files = (num_coupons - 1) // max_rows_per_file + 1
    
    # Write serial IDs to multiple files
    for file_num in range(num_files):
        wb = Workbook()
        ws = wb.active
        ws.append(["code"])  # Header
        start_index = file_num * max_rows_per_file
        end_index = min((file_num + 1) * max_rows_per_file, num_coupons)
        for serial_id in serial_ids[start_index:end_index]:
            ws.append([serial_id])
        wb.save(f"training_coupon_serial_ids_{file_num + 1}.xlsx")


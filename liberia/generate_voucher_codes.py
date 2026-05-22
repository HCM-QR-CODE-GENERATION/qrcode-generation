import random
from openpyxl import Workbook

def generate_serial_id(year, num_coupons):
    serial_ids = set()
    while (True):
        box_ref = str(random.randint(1, 99)).zfill(2)
        shrink_ref = str(random.randint(1, 99)).zfill(2)
        booklet_ref = str(random.randint(1, 9))
        unit_voucher = str(random.randint(1, 100)).zfill(3)
        randomized_chars = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        serial_id = f"{year}-{box_ref}-{shrink_ref}-{booklet_ref}-{unit_voucher}-{randomized_chars}"
        serial_ids.add(serial_id)
        if len(serial_ids) == num_coupons:
            break
    return serial_ids

if __name__ == "__main__":
    year = 2024
    num_coupons = 1335000
    max_rows_per_sheet = 700000  # Maximum number of rows per sheet in Excel
    
    # Generate serial IDs
    serial_ids_set = generate_serial_id(year, num_coupons)
    serial_ids = list(serial_ids_set)
    
    # Create Excel workbook
    wb = Workbook()
    
    # Add data to sheets
    for i in range(0, len(serial_ids), max_rows_per_sheet):
        sheet_name = f"Sheet {i // max_rows_per_sheet + 1}"
        ws = wb.create_sheet(title=sheet_name)
        ws.append(["Code"])  # Header
        for serial_id in serial_ids[i:i+max_rows_per_sheet]:
            ws.append([serial_id])
    
    # Remove default sheet
    wb.remove(wb["Sheet"])
    
    # Save the workbook
    wb.save("coupon_serial_ids.xlsx")

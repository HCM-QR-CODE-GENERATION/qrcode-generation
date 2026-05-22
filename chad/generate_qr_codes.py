import pandas as pd
import os

def format_code(a, b, c, d):
    return f"{a:02d}-{b:02d}-{c:02d}-{d:02d}"

def generate_first_sheet():
    """Generate 00-00-00-01 → 00-00-20-00"""
    
    codes = []
    a = 0
    b = 0
    c = 0
    
    for d in range(1, 100):  # 00-00-00-01 → 00-00-00-99
        codes.append(format_code(a, b, c, d))
    
    for c in range(1, 20):   # 00-00-01-00 → 00-00-19-99
        for d in range(0, 100):
            codes.append(format_code(a, b, c, d))
    
    # last block: 00-00-20-00
    codes.append(format_code(0, 0, 20, 0))

    return codes


def generate_remaining_codes():
    """Generate 00-00-20-01 → 01-00-00-00"""
    
    codes = []

    # First part: 00-00-20-01 → 00-00-20-99
    for d in range(1, 100):
        codes.append(format_code(0, 0, 20, d))
    
    # 00-00-21-00 → 00-00-99-99
    for c in range(21, 100):
        for d in range(0, 100):
            codes.append(format_code(0, 0, c, d))

    # 00-01-00-00 → 00-01-99-99
    for b in range(1, 100):
        for c in range(0, 100):
            for d in range(0, 100):
                codes.append(format_code(0, b, c, d))

    # 01-00-00-00 (final value)
    codes.append("01-00-00-00")

    return codes


def save_in_chunks(codes, chunk_size=100_000, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    total = len(codes)
    file_number = 1
    
    for start in range(0, total, chunk_size):
        chunk = codes[start:start + chunk_size]
        df = pd.DataFrame({"code": chunk})
        filename = f"{output_dir}/codes_part_{file_number:02d}.xlsx"
        df.to_excel(filename, index=False)
        print(f"Saved {filename} ({len(chunk)} rows)")
        file_number += 1


if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)

    print("Generating first sheet...")
    first_codes = generate_first_sheet()
    pd.DataFrame({"code": first_codes}).to_excel("output_vouchers/codes_first_range.xlsx", index=False)
    print("Saved output_vouchers/codes_first_range.xlsx", len(first_codes))

    print("Generating remaining sheets...")
    remaining = generate_remaining_codes()
    save_in_chunks(remaining, chunk_size=100_000)

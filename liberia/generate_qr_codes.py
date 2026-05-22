import pandas as pd
import pyqrcode
from PIL import Image, ImageDraw, ImageFont
import io

def generate_qr_code_with_code(data, code):
    qr = pyqrcode.create(data)
    qr_img_buffer = io.BytesIO()
    qr.png(qr_img_buffer, scale=8)
    qr_img_buffer.seek(0)
    qr_img = Image.open(qr_img_buffer)
    code_font = ImageFont.truetype("arial.ttf", 20)
    draw = ImageDraw.Draw(qr_img)
    code_width, code_height = draw.textsize(code, font=code_font)
    draw.text(((qr_img.width - code_width) / 2, qr_img.height - code_height - 10), code, font=code_font, fill='black')
    return qr_img

def generate_qr_codes_from_excel(excel_file, data_column, code_column, output_directory):
    df = pd.read_excel(excel_file)
    for index, row in df.iterrows():
        data = str(row[data_column])
        code = str(row[code_column])
        qr_img = generate_qr_code_with_code(data, code)
        filename = f"{output_directory}/qr_code_{index}.png"
        qr_img.save(filename)

if __name__ == "__main__":
    excel_file = "codes.xlsx"  # Update with your Excel file path
    data_column = "code"      # Update with the column containing the data for QR codes
    code_column = "code"      # Update with the column containing the code to embed
    output_directory = "output"           # Directory where QR codes will be saved

    generate_qr_codes_from_excel(excel_file, data_column, code_column, output_directory)

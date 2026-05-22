import pandas as pd
import pyqrcode
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from PIL import Image
import io
import os

def generate_qr_code_with_code(data, code):
    qr = pyqrcode.create(data)
    qr_img_buffer = io.BytesIO()
    qr.png(qr_img_buffer, scale=8)
    qr_img_buffer.seek(0)
    qr_img = Image.open(qr_img_buffer)
    return qr_img

def generate_qr_codes_to_pdf(excel_file, data_column, code_column, output_pdf, output_directory, file_count):
    df = pd.read_excel(excel_file)
    c = canvas.Canvas(output_pdf, pagesize=letter)

    x_offset = 50
    y_offset = 700
    qr_width = 50
    qr_height = 50
    spacing = 30

    for index, row in df.iterrows():
        data = str(row[data_column])
        code = str(row[code_column])
        qr_img = generate_qr_code_with_code(data, code)

        filename = f"{output_directory}/qr_code_{file_count}_{index}.png"
        qr_img.save(filename)
        
        # Create PIL image from BytesIO object
        # qr_img = Image.open(qr_img_data)
        
        # Draw the QR code image onto the PDF canvas
        c.drawImage(filename, x_offset, y_offset - qr_height, width=qr_width, height=qr_height, preserveAspectRatio=True)
        
        # Write the data and code next to the QR code
        c.drawString(x_offset + qr_width + 10, y_offset - 25, f"{code}")

        # Adjust the y_offset for the next QR code
        y_offset -= qr_height + spacing

        # If the QR code exceeds the page height, start a new page
        if y_offset < 50:
            c.showPage()
            y_offset = 700
        os.remove(filename) 

    c.save()
    print(f"PDF generated successfully: {output_pdf}")


if __name__ == "__main__":
    
    folder_path = "output_vouchers/national"   # Update with your Excel file path
    data_column = "code"      # Update with the column containing the data for QR codes
    code_column = "code"      # Update with the column containing the code to embed
    output_directory = "output"
    pdf_output = "pdfs"
    file_count = 1
    print("Folder path:", folder_path)
    print("Exists:", os.path.exists(folder_path))
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".xlsx"):
            excel_file = os.path.join(folder_path, file_name)
            output_pdf = os.path.join(pdf_output, f"{os.path.splitext(file_name)[0]}.pdf")
            generate_qr_codes_to_pdf(excel_file, data_column, code_column, output_pdf, output_directory, file_count)
            file_count = file_count + 1
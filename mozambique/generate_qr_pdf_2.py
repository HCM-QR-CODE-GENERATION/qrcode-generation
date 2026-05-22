import pandas as pd
import pyqrcode
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from PIL import Image
import io
import os


def generate_qr_code(data):
    qr = pyqrcode.create(data)
    qr_img_buffer = io.BytesIO()
    qr.png(qr_img_buffer, scale=6)  # Adjust scale for QR code size
    qr_img_buffer.seek(0)
    qr_img = Image.open(qr_img_buffer)
    return qr_img


def generate_qr_codes_to_pdf(excel_file, data_column, output_pdf, output_directory):
    # Ensure output directories exist
    os.makedirs(output_directory, exist_ok=True)
    os.makedirs(os.path.dirname(output_pdf), exist_ok=True)

    df = pd.read_excel(excel_file)
    c = canvas.Canvas(output_pdf, pagesize=letter)  # Portrait orientation

    page_width, page_height = letter
    qr_width = 70  # Width of each QR code
    qr_height = 70  # Height of each QR code
    x_margin = 50  # Left margin
    y_margin = 50  # Bottom margin
    spacing_x = 40  # Horizontal spacing between QR codes
    spacing_y = 40  # Vertical spacing between rows

    max_columns = 3  # 3 QR codes per row
    max_rows = 9  # 9 rows per page

    qr_count = 0

    for index, row in df.iterrows():
        try:
            data = str(row[data_column])
        except KeyError:
            print(f"Column {data_column} not found in {excel_file}.")
            return

        qr_img = generate_qr_code(data)

        # Save temporary QR code image
        filename = os.path.join(output_directory, f"qr_code_{index}.png")
        qr_img.save(filename)

        # Calculate position for this QR code
        col = qr_count % max_columns
        row = (qr_count // max_columns) % max_rows

        x_pos = x_margin + col * (qr_width + spacing_x)
        y_pos = page_height - y_margin - (row * (qr_height + spacing_y)) - qr_height

        # Draw the QR code onto the PDF
        c.drawImage(filename, x_pos, y_pos, width=qr_width, height=qr_height, preserveAspectRatio=True)

        # Add the text below the QR code
        text_x = x_pos + (qr_width / 2) - 35  # Center-align text below the QR code
        text_y = y_pos - 10
        c.drawString(text_x, text_y, data)

        # Remove temporary file
        os.remove(filename)

        qr_count += 1

        # Start a new page after filling the grid
        if (qr_count // max_columns) % max_rows == 0 and qr_count % (max_columns * max_rows) == 0:
            c.showPage()

    c.save()
    print(f"PDF generated successfully: {output_pdf}")


if __name__ == "__main__":
    folder_path = "output_vouchers_2"  # Folder containing Excel files
    data_column = "code"            # Column to generate QR codes from
    output_directory = "output"
    pdf_output = "pdfs2"

    # Create output directories
    os.makedirs(output_directory, exist_ok=True)
    os.makedirs(pdf_output, exist_ok=True)

    for file_name in os.listdir(folder_path):
        if file_name.endswith(".xlsx"):
            excel_file = os.path.join(folder_path, file_name)
            output_pdf = os.path.join(pdf_output, f"{os.path.splitext(file_name)[0]}.pdf")
            generate_qr_codes_to_pdf(excel_file, data_column, output_pdf, output_directory)

from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

def generate_qr_pdf(qr_codes, filename="qr_codes.pdf"):
  """
  Generates a PDF with text and QR code images for each provided code,
  handling multiple codes and page breaks.

  Args:
    qr_codes: List of strings containing the data for each QR code.
    filename: Optional filename for the PDF (default: "qr_codes.pdf").
  """
  c = canvas.Canvas(filename)
  c.setPageSize((210 * mm, 148.5 * mm))  # A5 landscape format

  # Set margins and gap between codes
  margin = 15 * mm
  gap = 10 * mm

  x_pos = margin  # Starting X position
  y_pos = c._pagesize[1] - margin  # Top margin for first row
  max_codes_per_row = int((c._pagesize[0] - 2 * margin - gap) / (image_width + gap))  # Codes per row

  for qr_code in qr_codes:
    # Generate QR code image (replace with your preferred library)
    qr_code_image = "your_qr_code_library.generate_qr_code_image(qr_code)"  # Placeholder

    # Resize image to fit within available space
    image_width = (c._pagesize[0] - 2 * margin - gap * (max_codes_per_row - 1)) / max_codes_per_row

    c.drawImage(qr_code_image, x_pos, y_pos - image_width, width=image_width, height=image_width)

    # Draw text box with QR code data
    text_box = c.beginText()
    text_box.setFont("Helvetica", 10)
    text_box.setTextOrigin(x_pos + image_width + gap, y_pos)
    text_box.textLines(qr_code)  # Wrap text if it overflows
    c.drawText(text_box)

    # Move to next position and handle page breaks
    x_pos += image_width + gap
    if x_pos > c._pagesize[0] - margin:
      # Start a new row or new page
      if y_pos - image_width - gap * 2 > margin:
        x_pos = margin
        y_pos -= image_width + gap * 2  # Adjust for vertical space
      else:
        c.showPage()  # Start a new page
        x_pos = margin
        y_pos = c._pagesize[1] - margin

  c.save()

# Replace with your list of QR code strings
qr_code_list = ["your_qr_code_data_1", "your_qr_code_data_2", ...]

generate_qr_pdf(qr_code_list)
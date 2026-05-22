import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

def create_image_grid(images, grid_size=(6, 6), output_pdf='image_grid.pdf'):
    num_images = len(images)
    if num_images == 0:
        print("No images found.")
        return

    num_rows, num_cols = grid_size
    total_pages = (num_images - 1) // (num_rows * num_cols) + 1

    with PdfPages(output_pdf) as pdf_pages:
        for page in range(total_pages):
            fig, ax = plt.subplots(num_rows, num_cols, figsize=(8, 6))
            fig.patch.set_alpha(0)  # Set background color of figure to transparent
            for i in range(num_rows):
                for j in range(num_cols):
                    index = page * num_rows * num_cols + i * num_cols + j
                    if index < num_images:
                        img_path = images[index]
                        ax[i, j].imshow(plt.imread(img_path))
                        ax[i, j].axis('off')
                    else:
                        ax[i, j].axis('off')
            plt.tight_layout()
            plt.subplots_adjust(left=0, right=1, top=1, bottom=0)  # Adjust layout to avoid cropping
            pdf_pages.savefig(fig, transparent=True)  # Set transparent=True
            plt.close()





if __name__ == "__main__":
    images_directory = '/home/beehyv/output'
    image_files = [os.path.join(images_directory, img) for img in os.listdir(images_directory) if img.endswith('.png')]

    create_image_grid(image_files)

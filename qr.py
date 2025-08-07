import qrcode
import time
from PIL import Image

def generate_qr(data):
    # Create QR code object
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    
    # Add data to QR code
    qr.add_data(data)
    qr.make(fit=True)

    # Create image with custom colors
    img = qr.make_image(fill_color="blue", back_color="white")

    # Save with timestamp to avoid overwriting
    filename = f"qr_{int(time.time())}.png"
    img.save(filename)

    print(f" QR Code saved as '{filename}'")

# Get user input
user_input = input("Enter the text or URL to generate QR Code: ").strip()

# Validate input
if user_input:
    generate_qr(user_input)
else:
    print("Error: Input cannot be empty.")

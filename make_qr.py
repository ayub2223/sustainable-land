"""Make a print-ready QR code for the egg packaging.

Usage:  python3 make_qr.py https://your-real-website-address
Creates qr-code.png (high resolution, for print) and qr-code.svg (vector, best for the printer).
"""
import sys
import qrcode
import qrcode.image.svg

url = sys.argv[1] if len(sys.argv) > 1 else sys.exit("Give the website address, e.g. python3 make_qr.py https://example.com")

def build():
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # still scans if the box gets scuffed or creased
        box_size=40,   # ~1300px wide: sharp when printed
        border=4,      # required white margin around the code, don't crop it
    )
    qr.add_data(url)
    qr.make(fit=True)
    return qr

build().make_image(fill_color="black", back_color="white").save("qr-code.png")
build().make_image(image_factory=qrcode.image.svg.SvgPathImage).save("qr-code.svg")
print(f"Saved qr-code.png and qr-code.svg -> {url}")

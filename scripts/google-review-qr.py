import qrcode
import qrcode.image.svg

URL = "https://search.google.com/local/writereview?placeid=ChIJCXxUuC1sYBMRyYrW8v-jmw0"
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=3, box_size=10)
qr.add_data(URL)
qr.make(fit=True)
img = qr.make_image(fill_color="#100f0e", back_color="#f8f5ee")
img.save("/workspace/chalet-elati-menu/public/google-review-qr.png")
svg = qr.make_image(image_factory=qrcode.image.svg.SvgPathImage, fill_color="#100f0e", back_color="#f8f5ee")
svg.save("/workspace/chalet-elati-menu/public/google-review-qr.svg")
print("modules", qr.modules_count, "version", qr.version)

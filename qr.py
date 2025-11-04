import cv2
from pyzbar import pyzbar

# Load the image containing the QR code
image = cv2.imread("qrcode.png")  # replace with your image file

# Decode QR codes in the image
decoded_objects = pyzbar.decode(image)

# Print the data from each QR code
for obj in decoded_objects:
    print("QR Code Data:", obj.data.decode("utf-8"))

# Optional: Draw rectangles around QR codes
for obj in decoded_objects:
    (x, y, w, h) = obj.rect
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

# Show the image with rectangles
cv2.imshow("QR Code Scanner", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

import cv2

# Configurable Parameters
source = "somya_gupta12.jpg"
destination = "newImage.png"
scale_percent = 50

# Read the image
src = cv2.imread(source, cv2.IMREAD_UNCHANGED)

# Check if the image was loaded successfully
if src is None:
    print("Error: Could not read the image.")
    exit()

# Calculate the new dimensions
new_width = int(src.shape[1] * scale_percent / 100)
new_height = int(src.shape[0] * scale_percent / 100)

# Resize the image
output = cv2.resize(src, (new_width, new_height))

# Save the resized image
cv2.imwrite(destination, output)

# Display the original and resized images
cv2.imshow("Original Image", src)
cv2.imshow("Resized Image", output)

cv2.waitKey(0)
cv2.destroyAllWindows()
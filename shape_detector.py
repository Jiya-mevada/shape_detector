import cv2
image = cv2.imread("shapes.jpg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, threshold = cv2.threshold(gray,127,255,cv2.THRESH_BINARY_INV)

contours, hierarchy = cv2.findContours(threshold,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

print("Total Objects:", len(contours))

cv2.drawContours(
    image,
    contours,
    -1,
    (0, 255, 0),
    3
)

cv2.imwrite("Threshold.jpg",threshold)
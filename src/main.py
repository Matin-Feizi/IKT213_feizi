import cv2

def print_image_information(image):
    height, width = image.shape[:2]
    channels = 1 if image.ndim == 2 else image.shape[2]
    print("Height:", height)
    print("Width:", width)
    print("Channels:", channels)
    print("Size:", image.size)
    print("Data type:", image.dtype)

def main():
    img = cv2.imread("data/lena.png")  # adjust path if needed
    if img is None:
        print("Error: could not load image.")
        return
    print_image_information(img)

if __name__ == "__main__":
    main()

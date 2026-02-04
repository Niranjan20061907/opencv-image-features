import cv2
import numpy as np
from matplotlib import pyplot as plt


def load_image(path):
    img = cv2.imread(path)
    if img is None:
        raise ValueError("Image not found. Check the path.")
    return img


def convert_to_gray(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def apply_blur(gray):
    return cv2.GaussianBlur(gray, (5, 5), 0)


def detect_edges(blur_img):
    return cv2.Canny(blur_img, 100, 200)


def find_and_draw_contours(original_img, edges):
    contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contour_img = original_img.copy()
    cv2.drawContours(contour_img, contours, -1, (0, 255, 0), 1)
    return contour_img


def display_results(images, titles):
    plt.figure(figsize=(10, 8))
    for i in range(len(images)):
        plt.subplot(2, 2, i + 1)
        if len(images[i].shape) == 2:
            plt.imshow(images[i], cmap="gray")
        else:
            plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB))
        plt.title(titles[i])
        plt.axis("off")
    plt.tight_layout()
    plt.show()


def main():
    image_path = "sample.jpg"
    img = load_image(image_path)
    gray = convert_to_gray(img)
    blur = apply_blur(gray)
    edges = detect_edges(blur)
    contour_img = find_and_draw_contours(img, edges)

    images = [img, gray, edges, contour_img]
    titles = ["Original Image", "Grayscale", "Edge Detection", "Contours"]

    display_results(images, titles)


if __name__ == "__main__":
    main()

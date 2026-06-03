import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg


def apply_filters(image_path):
    img = mpimg.imread(image_path)
    
    # Normalize only if needed
    if img.max() > 1:
        img = img / 255.0

    # Remove alpha channel if present
    img = img[..., :3]

    # Grayscale
    weights = np.array([0.299, 0.587, 0.114])
    grayscale = np.dot(img, weights)

    # Sepia
    sepia_matrix = np.array([
        [0.393, 0.769, 0.189],
        [0.349, 0.686, 0.168],
        [0.272, 0.534, 0.131]
    ])
    sepia = img.dot(sepia_matrix.T)
    sepia = np.clip(sepia, 0, 1)

    return grayscale, sepia


# Example usage
gray, sepia = apply_filters("image.jpg")

plt.subplot(1,2,1)
plt.imshow(gray, cmap='gray')
plt.title("Grayscale")

plt.subplot(1,2,2)
plt.imshow(sepia)
plt.title("Sepia")

plt.show()
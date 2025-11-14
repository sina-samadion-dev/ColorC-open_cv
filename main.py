import numpy as np

# an area of pixels suppose to be white pixels in img and img
def color_correct(white_area : np.ndarray, img : np.ndarray):
    img = img.copy()
    avg_pixel = np.mean(white_area, (0,1))
    gray_avg = np.mean(avg_pixel)
    color_scale = gray_avg / avg_pixel
    brightness_scale = 255 / gray_avg
    img = np.clip(img * color_scale * brightness_scale, 0, 255).astype(np.uint8)
    return img

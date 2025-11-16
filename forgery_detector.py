import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim
import os

def detect_forgery(real_image_path, suspected_image_path, output_folder):
    """
    Detects image forgery by comparing a real and a suspected image using SSIM.
    Generates a difference map highlighting tampered areas.

    Args:
        real_image_path (str): Path to the authentic (reference) image.
        suspected_image_path (str): Path to the potentially forged image.
        output_folder (str): Directory to save the difference image.

    Returns:
        tuple: (ssim_score, diff_image_filename)
               ssim_score (float): The SSIM score between the two images.
               diff_image_filename (str): The filename of the saved difference map.
    """

    # Load the images
    img_real = cv2.imread(real_image_path)
    img_suspected = cv2.imread(suspected_image_path)

    if img_real is None:
        raise ValueError(f"Could not read real image: {real_image_path}")
    if img_suspected is None:
        raise ValueError(f"Could not read suspected image: {suspected_image_path}")

    # Ensure both images have the same dimensions for comparison
    if img_real.shape != img_suspected.shape:
        # Resize suspected image to match real image
        img_suspected = cv2.resize(img_suspected, (img_real.shape[1], img_real.shape[0]), interpolation=cv2.INTER_AREA)
        print(f"Resized suspected image to {img_suspected.shape[:2]} to match real image.")

    # Convert images to grayscale for SSIM calculation
    gray_real = cv2.cvtColor(img_real, cv2.COLOR_BGR2GRAY)
    gray_suspected = cv2.cvtColor(img_suspected, cv2.COLOR_BGR2GRAY)

    # Compute the Structural Similarity Index (SSIM)
    # The 'data_range' argument is important for correct SSIM calculation.
    # For 8-bit grayscale images, the range is 0-255.
    (score, diff) = ssim(gray_real, gray_suspected, full=True, data_range=255)
    
    # The 'diff' image contains the actual differences (0-1 range).
    # We need to convert it to an 8-bit unsigned integer array (0-255)
    # and then scale it so that regions with differences are visible.
    diff = (diff * 255).astype("uint8")

    # Use thresholding to create a binary mask of significant differences
    # Pixels above the threshold are considered "different"
    thresh = cv2.threshold(diff, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
    
    # Find contours on the thresholded image
    # These contours will outline the areas of significant difference
    contours = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = contours[0] if len(contours) == 2 else contours[1]

    # Create a blank image to draw the differences on the suspected image
    # We'll draw rectangles around the areas of difference
    diff_output_img = img_suspected.copy() # Start with the suspected image

    # Loop over the contours and draw rectangles on the suspected image
    for c in contours:
        # If the contour area is too small, it might be noise, so skip it
        if cv2.contourArea(c) > 50: # You can adjust this threshold
            x, y, w, h = cv2.boundingRect(c)
            cv2.rectangle(diff_output_img, (x, y), (x + w, y + h), (0, 0, 255), 2) # Red rectangle

    # Save the difference image
    diff_filename = f"diff_{os.path.basename(suspected_image_path)}"
    diff_filepath = os.path.join(output_folder, diff_filename)
    cv2.imwrite(diff_filepath, diff_output_img)

    return score, diff_filename
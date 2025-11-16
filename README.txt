🖼️ Image Forgery Detector
This project is a Flask-based web application designed to detect potential image forgery. It allows a user to upload two images: a trusted "reference" image and a "suspected" image. The system compares them using the Structural Similarity Index (SSIM), provides a similarity score, and generates a "difference map" that highlights areas of potential tampering.

Important Disclaimer: This is a prototype and educational tool. It uses SSIM, which is excellent for detecting perceptual differences. It may not detect highly sophisticated forgeries, such as "copy-move" forgeries from within the same image (if the source and destination are not compared) or alterations that are perceptually identical. For robust, forensic-grade analysis, more advanced techniques like Error Level Analysis (ELA) or machine learning models are required.

🚀 Key Features
Simple Web Interface: A clean, easy-to-use web page built with Flask and HTML/CSS.

Dual Image Upload: Users must provide two images (a real one and a suspected one) for comparison.

SSIM Scoring: Calculates the Structural Similarity Index (SSIM) score, a value between -1 and 1 (where 1 is a perfect match).

Difference Map: Generates a visual report by drawing red rectangles on the suspected image to highlight areas that are significantly different from the reference image.

📂 Project Structure
Here is the file structure for the project:

Image_Forgery_Detector/
├── app.py                  # The main Flask web server
├── forgery_detector.py       # Core logic for comparing images
├── requirements.txt        # List of Python libraries needed
├── README.md               # You are here!
├── uploads/                # Folder where uploaded images are stored
├── static/
│   └── style.css           # Simple styling for the webpage
└── templates/
    └── index.html          # The webpage for uploading and results
🛠️ Installation & Setup
Follow these steps to get the project running on your local machine.

1. Prerequisites
Python 3.7+

pip (Python package installer)

2. Clone or Download the Repository
Download the project files as a ZIP or clone the repository (if you have Git):

Bash

git clone https://github.com/your-username/Image_Forgery_Detector.git
cd Image_Forgery_Detector
(If you download a ZIP, unzip it and navigate to the folder in your terminal).

3. Create a Virtual Environment
It is highly recommended to use a virtual environment to manage project dependencies.

Bash

# Create the virtual environment
python -m venv venv
4. Activate the Virtual Environment
On Windows:

Bash

.\venv\Scripts\activate
On macOS/Linux:

Bash

source venv/bin/activate
5. Install Dependencies
With your virtual environment active, install the required Python libraries:

Bash

pip install -r requirements.txt
6. Run the Application
You are now ready to start the Flask server:

Bash

python app.py
7. View in Browser
Open your web browser and navigate to the following address:

http://127.0.0.1:5000

📖 How to Use
Open the web application in your browser.

Click "Choose File" for the "Reference (Real) Image" and select your authentic image.

Click "Choose File" for the "Suspected (Forged) Image" and select the image you want to check.

Click the "Detect Forgery" button.

The page will reload, showing the results:

SSIM Score: A score near 1.0 means the images are very similar or identical. A lower score suggests differences.

Image Comparison: You will see the Reference Image, the Suspected Image, and the Difference Map.

Difference Map: This image shows the suspected image with red rectangles drawn around any areas that the system detected as significantly different from the reference.

🔬 How It Works (Technical Details)
The core logic resides in forgery_detector.py.

Image Loading: The two images are loaded using cv2.imread().

Preprocessing: For a valid comparison, the images must be the same size. The code resizes the suspected image to match the dimensions of the real image.

Grayscale Conversion: Both images are converted to grayscale. SSIM is typically performed on single-channel (grayscale) images as it's concerned with structural and luminance changes, not color.

SSIM Calculation: The ssim function from scikit-image is called. It's set to full=True, which means it returns two values:

score: The overall SSIM score (a float).

diff: A "difference image" where pixels are weighted by their local dissimilarity.

Difference Map Generation:

The returned diff image is scaled from a float (0-1) to an 8-bit integer (0-255).

Thresholding: cv2.threshold with cv2.THRESH_OTSU is used. This automatically finds an optimal threshold value to binarize the image, separating "different" pixels (forgery) from "similar" pixels (background).

Finding Contours: cv2.findContours is used on the thresholded image to find the outlines of all the "different" regions.

Drawing Rectangles: The code iterates over these contours. If a contour's area is large enough (to filter out tiny noise), cv2.boundingRect is used to get its (x, y, w, h) coordinates, and a red rectangle is drawn on a copy of the suspected image.

Saving Output: The new image with the red rectangles is saved to the uploads folder, and its filename is sent back to the Flask app to be displayed.

🔮 Future Improvements
This project is a great starting point. To make it more robust, you could:

Integrate Error Level Analysis (ELA): This technique highlights differences in compression levels within an image, which can be a strong indicator of forgery.

Implement Noise Print Analysis: Advanced models (like those from Camera-based Splicing Detection) can identify forgery by analyzing the sensor's unique "noise fingerprint."

Train a CNN Model: A Convolutional Neural Network (CNN) could be trained on a large dataset of real and forged images (e.g., CASIA) to automatically learn the patterns of digital tampering.

Analyze EXIF Data: Extract and compare the EXIF metadata (camera model, software, date/time) of the two images. Mismatched data is a red flag.

Enhance Visualization: Instead of rectangles, use a heatmap overlay on the suspected image to show the degree of difference.
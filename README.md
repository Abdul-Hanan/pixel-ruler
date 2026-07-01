# pixel-ruler

Detects straight lines in an image using Hough transform and reports their pixel lengths.

## Description
This project demonstrates how to use OpenCV and NumPy to automatically detect significant straight lines within an image using the Probabilistic Hough Line Transform. It then calculates the pixel length of each detected line segment and displays this information both in the console and overlaid onto a visual output image. The script includes a self-contained synthetic image generator, making it runnable out-of-the-box without any external image files. All visual outputs are saved to files, ensuring it runs correctly on headless servers without a display.

## How to Run

1.  **Install dependencies**:
    Ensure you have Python installed. Then, install the required libraries using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the script**:
    Execute the `main.py` script:
    ```bash
    python main.py
    ```

## Output

Upon successful execution, the script will:
- Print a summary of detected lines and their lengths to the console.
- Generate and save three image files in the current directory:
    - `input_synthetic_image.png`: The internally generated test image.
    - `output_edges.png`: The result of the Canny edge detection step.
    - `output_detected_lines.png`: The input image with all detected lines drawn in random colors and their calculated pixel lengths annotated.
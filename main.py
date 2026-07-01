import cv2
import numpy as np

def generate_synthetic_image(width=400, height=400):
    """
    Generates a synthetic image with several distinct straight lines for testing.
    """
    # Create a white background image (BGR format for OpenCV)
    img = np.full((height, width, 3), 255, dtype=np.uint8)

    # Draw various lines with different colors and orientations
    # Red horizontal line
    cv2.line(img, (50, 100), (350, 100), (0, 0, 255), 3) # BGR: Blue, Green, Red
    # Green vertical line
    cv2.line(img, (200, 50), (200, 350), (0, 255, 0), 3)
    # Blue diagonal line (top-left to bottom-right)
    cv2.line(img, (70, 70), (330, 330), (255, 0, 0), 3)
    # Yellow diagonal line (bottom-left to top-right)
    cv2.line(img, (50, 300), (300, 50), (0, 255, 255), 3) # Yellow is Green + Red
    # Shorter magenta line, slightly angled
    cv2.line(img, (10, 200), (100, 210), (255, 0, 255), 2) # Magenta is Blue + Red

    return img

def main():
    """
    Main function to generate an image, detect lines, calculate their lengths,
    and save the results to files without any GUI interaction.
    """
    print("Starting Pixel Ruler project...")

    # 1. Generate a synthetic test image in memory
    input_image = generate_synthetic_image()
    print("Synthetic image generated.")
    # Save the generated input image for reference
    cv2.imwrite("input_synthetic_image.png", input_image)
    print("Saved input image as input_synthetic_image.png")

    # 2. Pre-process the image for line detection
    # Convert the image to grayscale
    gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
    # Apply Gaussian blur to reduce noise and improve edge detection quality
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    # Perform Canny edge detection
    # The thresholds (50, 150) determine what is considered a strong or weak edge.
    edges = cv2.Canny(blurred, 50, 150, apertureSize=3)
    # Save the edge detection result for visualization
    cv2.imwrite("output_edges.png", edges)
    print("Saved edge detection result as output_edges.png")

    # 3. Apply Probabilistic Hough Line Transform to detect line segments
    # Parameters for HoughLinesP:
    # - edges: The output of the edge detector (Canny).
    # - rho: Distance resolution of the accumulator in pixels. (1 pixel)
    # - theta: Angle resolution of the accumulator in radians. (1 degree)
    # - threshold: Minimum number of votes (intersections in accumulator cell)
    #              to be considered a line. A higher value means fewer, but stronger, lines.
    # - minLineLength: Minimum length of a line to be considered. Line segments
    #                  shorter than this are rejected.
    # - maxLineGap: Maximum allowed gap between points on the same line to link them.
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 100, minLineLength=50, maxLineGap=10)

    # 4. Process detected lines: calculate length and draw on an output image
    # Create a copy of the original image to draw the detected lines and text on
    output_image = input_image.copy()
    detected_line_count = 0
    cumulative_length_pixels = 0.0

    if lines is not None:
        print(f"\nDetected {len(lines)} line segments:")
        for i, line in enumerate(lines):
            # Extract line endpoints (x1, y1, x2, y2)
            x1, y1, x2, y2 = line[0]

            # Calculate the Euclidean pixel length of the line segment
            length = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            cumulative_length_pixels += length
            detected_line_count += 1

            # Draw the detected line on the output image
            # Use a random color for each line to distinguish them visually
            color = (int(np.random.randint(0, 255)), int(np.random.randint(0, 255)), int(np.random.randint(0, 255)))
            cv2.line(output_image, (x1, y1), (x2, y2), color, 2)

            # Add text to display the length near the midpoint of the line
            mid_x, mid_y = (x1 + x2) // 2, (y1 + y2) // 2
            text = f"{length:.2f} px"
            # cv2.FONT_HERSHEY_SIMPLEX is a common font type
            cv2.putText(output_image, text, (mid_x + 5, mid_y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1, cv2.LINE_AA)

            print(f"  Line {i+1}: Start=({x1}, {y1}), End=({x2}, {y2}), Length={length:.2f} pixels")
    else:
        print("No significant straight lines detected.")

    print(f"\nSummary:")
    print(f"  Total significant lines detected: {detected_line_count}")
    print(f"  Cumulative length of all detected lines: {cumulative_length_pixels:.2f} pixels")

    # 5. Save the final output image with detected lines and their lengths
    cv2.imwrite("output_detected_lines.png", output_image)
    print("Saved output image with detected lines and lengths as output_detected_lines.png")

    print("\nPixel Ruler project finished successfully.")

if __name__ == "__main__":
    main()
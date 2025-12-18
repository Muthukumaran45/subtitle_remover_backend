import cv2
import easyocr
import numpy as np
import torch

# 🔍 Detect GPU availability
USE_GPU = torch.cuda.is_available()

print("🚀 EasyOCR running on:", "GPU" if USE_GPU else "CPU")

# Initialize OCR reader with auto GPU/CPU
reader = easyocr.Reader(["en"], gpu=USE_GPU)

def remove_subtitles(input_path: str, output_path: str):
    cap = cv2.VideoCapture(input_path)

    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, (frame_width, frame_height))

    # Total frames
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"🎞️ Total frames: {total_frames}")

    frame_number = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_number += 1
        print(f"Processing frame {frame_number}/{total_frames}")

        # OCR detection
        results = reader.readtext(frame)

        # Create mask
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        for (bbox, _, _) in results:
            top_left = tuple(map(int, bbox[0]))
            bottom_right = tuple(map(int, bbox[2]))
            cv2.rectangle(mask, top_left, bottom_right, 255, -1)

        # Inpaint subtitle regions
        inpainted = cv2.inpaint(frame, mask, 3, cv2.INPAINT_TELEA)
        out.write(inpainted)

    cap.release()
    out.release()

    print(f"✅ Video processing completed: {output_path}")

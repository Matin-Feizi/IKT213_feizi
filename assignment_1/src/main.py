import cv2
from pathlib import Path

def print_image_information(image):
    h, w = image.shape[:2]
    c = 1 if image.ndim == 2 else image.shape[2]
    print("Height:", h)
    print("Width:", w)
    print("Channels:", c)
    print("Size:", image.size)
    print("Data type:", image.dtype)

def step_iv():
    # load lena.png from assignment_1/data/
    project_root = Path(__file__).resolve().parents[1]
    img_path = project_root / "data" / "lena.png"
    img = cv2.imread(str(img_path))
    if img is None:
        print(f"Error: could not load image at {img_path}")
        return
    print("--- Step IV: lena.png info ---")
    print_image_information(img)

def step_v():
    # save webcam info to assignment_1/solutions/camera_outputs.txt
    project_root = Path(__file__).resolve().parents[1]
    out_dir = project_root / "solutions"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "camera_outputs.txt"

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # default camera
    if not cap.isOpened():
        print("Error: could not open webcam (index 0)")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"fps: {fps}\n")
        f.write(f"height: {height}\n")
        f.write(f"width: {width}\n")

    print(f"--- Step V: saved webcam info to {out_path}")

def main():
    step_iv()
    step_v()

if __name__ == "__main__":
    main()

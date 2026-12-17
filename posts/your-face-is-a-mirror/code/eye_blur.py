"""eye_blur.py - blur your eyes and glasses before the video call sees them.

Savvy Security LLC demo. Based on the mitigation idea in Long et al.,
"Private Eye" (IEEE S&P 2023): blur the reflective parts of the face.

Install:  pip install "opencv-python<5" pyvirtualcam
Run:      python eye_blur.py          (press q to quit)

With pyvirtualcam installed (and a virtual camera driver such as
OBS Virtual Camera or v4l2loopback), pick "OBS Virtual Camera" as the
camera in Zoom/Teams/Meet. Without it, you just get a preview window.
"""
import cv2

FACE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
EYES = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye_tree_eyeglasses.xml")
if FACE.empty() or EYES.empty():
    raise SystemExit('Face/eye models missing. Run: pip install "opencv-python<5"')

PAD = 0.35  # grow each eye box by 35% so glasses frames get covered too


def blur_eyes(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    for (fx, fy, fw, fh) in FACE.detectMultiScale(gray, 1.2, 5, minSize=(80, 80)):
        top_half = gray[fy:fy + fh // 2, fx:fx + fw]  # eyes live in the top half of a face
        for (ex, ey, ew, eh) in EYES.detectMultiScale(top_half, 1.1, 4):
            px, py = int(ew * PAD), int(eh * PAD)
            x1, y1 = max(fx + ex - px, 0), max(fy + ey - py, 0)
            x2 = min(fx + ex + ew + px, frame.shape[1])
            y2 = min(fy + ey + eh + py, frame.shape[0])
            frame[y1:y2, x1:x2] = cv2.GaussianBlur(frame[y1:y2, x1:x2], (0, 0), 9)
    return frame


def main():
    cam = cv2.VideoCapture(0)
    ok, frame = cam.read()
    if not ok:
        raise SystemExit("No webcam found.")
    h, w = frame.shape[:2]
    try:
        import pyvirtualcam
        vcam = pyvirtualcam.Camera(width=w, height=h, fps=30)
        print("Sending to virtual camera:", vcam.device)
    except Exception:
        vcam = None
        print("Preview only (pyvirtualcam or a virtual camera driver not found).")

    while ok:
        out = blur_eyes(frame)
        if vcam:
            vcam.send(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))
        cv2.imshow("eye_blur preview - q to quit", out)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
        ok, frame = cam.read()
    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

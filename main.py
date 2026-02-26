from flask import Flask, render_template, Response
import cv2
import atexit

app = Flask(__name__)

camera = None  # Initialize later


def get_camera():
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
        if not camera.isOpened():
            raise RuntimeError("Could not start camera")
    return camera


def generate_frames():
    cam = get_camera()

    while True:
        success, frame = cam.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue

        frame_bytes = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n'
        )


@atexit.register
def cleanup():
    global camera
    if camera is not None:
        camera.release()


@app.route('/')
def index():
    return render_template('index.html', use_video=True)


@app.route('/video')
def video():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


if __name__ == "__main__":
    # IMPORTANT: disable reloader or camera opens twice
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)

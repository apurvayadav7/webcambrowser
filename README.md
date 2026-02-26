# Webcam Stream Server

A simple Flask-based application that streams your PC's webcam to other devices on the same network in real-time.

## Features

- 📹 **Live Webcam Streaming**: Stream your PC's webcam to any device on your network
- 🌐 **Network Accessible**: Access the stream from any browser on the same network
- 🚀 **Easy Setup**: Simple installation with minimal dependencies
- 🎨 **Dark UI**: Clean, responsive dark theme interface
- 🔄 **Real-time Feed**: Continuously streams video frames using Motion JPEG format

## Requirements

- Python 3.7+
- OpenCV (cv2)
- Flask

## Installation

1. **Clone or download this project** to your local machine

2. **Install dependencies**:
   ```bash
   pip install flask opencv-python
   ```

## Usage

1. **Run the application**:
   ```bash
   python "New Python Source File.py"
   ```
   
   The server will start on `http://localhost:5000`

2. **Access the stream**:
   - **From the same PC**: Open your browser and go to `http://localhost:5000`
   - **From another device on the same network**: 
     - Find your PC's IP address (e.g., `192.168.1.100`)
     - On another device, open your browser and go to `http://<your-pc-ip>:5000`

## Finding Your PC's IP Address

### On Windows:
```bash
ipconfig
```
Look for the IPv4 address (usually starts with 192.168.x.x or 10.x.x.x)

### On Mac/Linux:
```bash
ifconfig
```

## Configuration

You can modify the following settings in the Python file:

- **Port**: Change `port=5000` to any available port
- **Camera Index**: Change `cv2.VideoCapture(0)` to use a different camera
- **Debug Mode**: Set `debug=False` for production use

### Example Configuration:
```python
# Use port 8080 instead
app.run(host='0.0.0.0', port=8080, debug=True, use_reloader=False)

# Use second camera (if available)
camera = cv2.VideoCapture(1)
```

## How It Works

1. Flask web server listens on all network interfaces (0.0.0.0)
2. Opens your default webcam using OpenCV
3. Captures frames and encodes them as JPEG images
4. Streams frames using Motion JPEG format (multipart/x-mixed-replace)
5. Browser displays the stream in real-time

## Troubleshooting

### Camera Not Found
- Ensure your webcam is connected and working
- Try changing camera index: `cv2.VideoCapture(0)` → `cv2.VideoCapture(1)`
- Check if another application is using the camera

### Cannot Connect from Another Device
- Ensure both devices are on the same network/WiFi
- Check Windows Firewall settings (allow Python through firewall)
- Verify you're using the correct IP address and port
- Try pinging your PC from the other device to confirm network connectivity

### Port Already in Use
- Change the port number to an available one, e.g., `port=8080`
- Or kill the process using that port

## Security Note

This application streams without authentication. Use only on trusted networks. For production use, consider adding:
- SSL/HTTPS
- User authentication
- IP whitelisting

## License

Free to use and modify for personal projects.

## Support

For issues or improvements, check your:
- Network connectivity
- Firewall settings
- Camera permissions
- Python package installation

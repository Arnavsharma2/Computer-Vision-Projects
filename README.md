# Computer Vision Projects

Portfolio of computer vision applications including gesture volume control, object detection, and virtual background replacement.

## What It Does

- **Gesture Volume Control**: Controls system volume using hand gestures (thumb-index finger distance)
- **Object Detection**: Real-time object detection using MobileNetSSD (20 object classes)
- **Virtual Background**: Removes webcam background and replaces with images using AI segmentation

Controls:
- Gesture Volume Control: `q` to quit, adjust volume with hand gestures
- Object Detection: `q` to quit
- Virtual Background: `a`/`d` to switch backgrounds, `q` to quit

## How It Works

1. **Gesture Volume Control**: Detects hand landmarks, calculates finger distance, maps to volume, sends macOS commands
2. **Object Detection**: Loads MobileNetSSD model, processes webcam frames, draws bounding boxes around detected objects
3. **Virtual Background**: Uses cvzone SelfiSegmentation to detect person, composites onto background images

## Dependencies

- `opencv-python` - Computer vision and video processing
- `mediapipe` - Hand landmark detection
- `cvzone` - AI segmentation models
- `numpy` - Array operations
- `osascript` - macOS system control (gesture volume)

## Technical Details

- Gesture Control: MediaPipe hand tracking, 50-450px distance range
- Object Detection: MobileNetSSD Caffe model, 300x300 input, 80% confidence threshold
- Virtual Background: MediaPipe Selfie Segmentation
- All projects support real-time webcam processing

import cv2 as cv
weightpath = "MobileNetSSD_deploy.caffemodel"
configpath = "MobileNetSSD_deploy.prototxt"
CLASSES = [
    "background", "aeroplane", "bicycle", "bird", "boat",
    "bottle", "bus", "car", "cat", "chair", "cow",
    "diningtable", "dog", "horse", "motorbike", "person",
    "pottedplant", "sheep", "sofa", "train", "tvmonitor"
]
unq = cv.dnn_DetectionModel(weightpath, configpath)
unq.setInputSize(300, 300)
unq.setInputScale(1.0/127.5)
unq.setInputMean((127.5, 127.5, 127.5))
unq.setInputSwapRB(True)

cap = cv.VideoCapture(0)
# cap.set(3, 640)
# cap.set(4, 480)

while True:
    success,img = cap.read()
    if not success:
        print(f"Failed to read frame")
        break
    
    classID, confidence, bBox = unq.detect(img, confThreshold = 0.8)
    if len(classID) != 0:
        if classID is not None:
            for classID, confidence, bBox in zip(classID.flatten(), confidence.flatten(), bBox):
                x, y, w, h = bBox
                cv.rectangle(img, (x, y), (x + w, y + h), color=(0, 255, 0), thickness=3)
                label = f"{CLASSES[classID]}: {confidence:.2f}"
                cv.putText(img, label, (x, y-10), fontFace=cv.FONT_HERSHEY_COMPLEX_SMALL, fontScale=5, color=(255, 0, 0), thickness=3)
        cv.imshow('Image', img)
        key = cv.waitKey(1)
        if key == ord('q'):
            break
    
cap.release()
cv.destroyAllWindows()
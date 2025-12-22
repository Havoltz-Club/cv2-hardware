

import cv2
import numpy as np

import requests

'''
INFO SECTION
- if you want to monitor raw parameters of ESP32CAM, open the browser and go to http://192.168.x.x/status
- command can be sent through an HTTP get composed in the following way http://192.168.x.x/control?var=VARIABLE_NAME&val=VALUE (check varname and value in status)
'''

def set_resolution(url: str, index: int=1, verbose: bool=False):
    try:
        if verbose:
            resolutions = "10: UXGA(1600x1200)\n9: SXGA(1280x1024)\n8: XGA(1024x768)\n7: SVGA(800x600)\n6: VGA(640x480)\n5: CIF(400x296)\n4: QVGA(320x240)\n3: HQVGA(240x176)\n0: QQVGA(160x120)"
            print("available resolutions\n{}".format(resolutions))

        if index in [10, 9, 8, 7, 6, 5, 4, 3, 0]:
            requests.get(url + "/control?var=framesize&val={}".format(index))
        else:
            print("Wrong index")
    except:
	    print("SET_RESOLUTION: something went wrong")

def set_quality(url: str, value: int=1, verbose: bool=False):
    try:
        if value >= 10 and value <=63:
            requests.get(url + "/control?var=quality&val={}".format(value))
    except:
	    print("SET_QUALITY: something went wrong")

def set_awb(url: str, awb: int=1):
    try:
        awb = not awb
        requests.get(url + "/control?var=awb&val={}".format(1 if awb else 0))
    except:
	    print("SET_QUALITY: something went wrong")
	    return awb

# ESP32 URL (default)
DEFAULT_URL = "http://192.168.4.1/"
AWB = True


def get_camera_capture():
    url_in = input(f"Camera URL (press Enter for {DEFAULT_URL}): ").strip()
    url = url_in if url_in else DEFAULT_URL

    try:
        set_resolution(url.rstrip('/'), index=4)
    except Exception:
        print("SET_RESOLUTION: warning — couldn't set resolution")

    print(f"Opening camera stream at: {url}")
    cap = cv2.VideoCapture(url)
    return cap, url


# Face recognition setup (use OpenCV bundled haarcascade)
face_classifier = None
try:
    face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    if face_classifier.empty():
        face_classifier = None
        print('Warning: Haarcascade not found in OpenCV data; face detection disabled')
except Exception:
    face_classifier = None
    print('Warning: failed to load face cascade; face detection disabled')


cap, URL = get_camera_capture()

if __name__ == '__main__':
    while True:
        if not cap.isOpened():
            print('Error: VideoCapture not opened. Check URL and network (curl http://ip).')
            break

        ret, frame = cap.read()
        if not ret or frame is None:
            print('Warning: failed to read frame')
            if cv2.waitKey(100) & 0xFF == 27:
                break
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        if face_classifier is not None:
            faces = face_classifier.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            for (x, y, w, h) in faces:
                frame = cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 255, 0), 2)

        cv2.imshow("frame", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('r'):
            try:
                idx = int(input("Select resolution index: "))
                set_resolution(URL.rstrip('/'), index=idx, verbose=True)
            except Exception:
                print('Invalid resolution input')

        elif key == ord('q'):
            try:
                val = int(input("Set quality (10 - 63): "))
                set_quality(URL.rstrip('/'), value=val)
            except Exception:
                print('Invalid quality input')

        elif key == ord('a'):
            AWB = set_awb(URL.rstrip('/'), AWB)

        elif key == 27:
            break

    cv2.destroyAllWindows()
    cap.release()

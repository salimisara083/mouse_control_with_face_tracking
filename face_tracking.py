import cv2
import pyautogui 
pyautogui.FAILSAFE = False


def ishow(img):
    cv2.imshow("img", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


face_model = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

video = True
CENTER = (320, 240)
while video :
    cam = cv2.VideoCapture(0)
    _,img_webcam = cam.read() 
    img_webcam = cv2.flip(img_webcam, 1)
    img_webcam_c = img_webcam.copy()
    gray = cv2.cvtColor(img_webcam_c, cv2.COLOR_BGR2GRAY) 
    try :
        face = face_model.detectMultiScale(gray) 
        x0 = face[0][0]
        y0 = face[0][1]
        x1 = x0 + face[0][2]
        y1 = y0 + face[0][3]

    except IndexError :
        cv2.imshow("video",img_webcam_c)
        if cv2.waitKey(1) != -1 :
            video = False
            cv2.destroyAllWindows()
            cam.release()
        continue

    out = cv2.rectangle(img_webcam_c, (x0, y0), (x1, y1), (0, 255, 0), 3)
    center_x = x0 + face[0][2]/2
    center_y = y0 + face[0][3]/2
    
    if x0 > 200 and y0 >120 and x1 < 440 and y1 < 360 :
        out = cv2.rectangle(out, (200, 120), (440, 360), (255, 255, 255), 4)
    else :
        out = cv2.rectangle(out, (200, 120), (440, 360), (0, 0, 2555), 4)
        pyautogui.move(center_x - 320 , center_y - 240)

    cv2.imshow("video",out)
    
    if cv2.waitKey(1) != -1 :
        video = False
        cv2.destroyAllWindows()
        cam.release()
    

cam.release()





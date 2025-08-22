import cv2
cap = cv2.VideoCapture(0)
i = 0
while True:
    ret, frame = cap.read()

    if ret:
        cv2.imshow('capture', frame)
    k = cv2.waitKey(1)
    if k == ord(' '):
        break
    elif k == ord('s'):
        cv2.imwrite(str(i) + '.jpg', frame)

cap.release()
cv2.destroyAllWindows()
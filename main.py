camera = Camera()

detector = HandDetector()

while True:

    frame = camera.get_frame()

    detector.detect(frame)

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) == ord("q"):
        break
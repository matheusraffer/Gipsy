from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import mediapipe as mp
import cv2

BaseOptions = python.BaseOptions

VisionRunningMode = vision.RunningMode

options = vision.HandLandmarkerOptions(

    base_options=BaseOptions(
        model_asset_path="models/hand_landmarker.task"
    ),

    running_mode=VisionRunningMode.VIDEO,

    num_hands=1
)

detector = vision.HandLandmarker.create_from_options(options)
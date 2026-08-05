from pathlib import Path
import time

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


class HandDetector:
    """Carrega o MediaPipe e retorna os landmarks da primeira mao detectada."""

    def __init__(self, model_path=None, num_hands=1):
        model_path = model_path or Path(__file__).parent.parent / "models" / "hand_landmarker.task"
        options = vision.HandLandmarkerOptions(
            base_options=python.BaseOptions(model_asset_path=str(model_path)),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=num_hands,
        )
        self._detector = vision.HandLandmarker.create_from_options(options)
        self._ultimo_timestamp_ms = -1

    def detectar(self, frame):
        """Retorna uma lista com 21 landmarks ou None se nao houver mao."""
        imagem_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        imagem = mp.Image(image_format=mp.ImageFormat.SRGB, data=imagem_rgb)
        timestamp_ms = max(time.monotonic_ns() // 1_000_000, self._ultimo_timestamp_ms + 1)
        self._ultimo_timestamp_ms = timestamp_ms
        resultado = self._detector.detect_for_video(imagem, timestamp_ms)
        return resultado.hand_landmarks[0] if resultado.hand_landmarks else None

    def fechar(self):
        self._detector.close()

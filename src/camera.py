import cv2


class Camera:
    """Abre a webcam e fornece frames."""

    def __init__(self, indice=0):
        self._camera = cv2.VideoCapture(indice)
        if not self._camera.isOpened():
            raise RuntimeError(f"Nao foi possivel abrir a camera {indice}.")

    def capturar_frame(self):
        sucesso, frame = self._camera.read()
        return cv2.flip(frame, 1) if sucesso else None

    def fechar(self):
        self._camera.release()

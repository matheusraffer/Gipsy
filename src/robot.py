from src.arduino import ArduinoController
from src.gesture_recognition import pinca


class Robot:
    """Coordena camera, deteccao, calculo dos servos e comunicacao serial."""

    def __init__(self, camera, detector, servos, arduino=None):
        self.camera = camera
        self.detector = detector
        self.servos = servos
        self.arduino = arduino or ArduinoController()
        try:
            self.arduino.conectar()
        except ConnectionError as erro:
            # A deteccao continua ativa, mas nenhum comando e enviado enquanto
            # a porta estiver sendo usada por outro programa.
            print(f"AVISO: {erro}")
            self.arduino = None

    def atualizar(self):
        """Processa um frame e retorna frame, landmarks e angulos."""
        frame = self.camera.capturar_frame()
        if frame is None:
            return None, None, None

        landmarks = self.detector.detectar(frame)
        if landmarks is None:
            return frame, None, None

        angulos = self.servos.calcular_angulos(landmarks, pinca(landmarks))
        if self.arduino is not None:
            self.arduino.enviar(angulos)

        return frame, landmarks, angulos

    def fechar(self):
        self.detector.fechar()
        self.camera.fechar()
        if self.arduino is not None:
            self.arduino.fechar()

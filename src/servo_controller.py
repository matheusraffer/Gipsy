import math

from src.utils import limitar, suavizar


class ServoController:
    """Converte landmarks e gestos em angulos, sem acessar hardware."""

    def __init__(self, fator_suavizacao=0.1):
        self.fator_suavizacao = fator_suavizacao
        self._base_suave = 90

    def calcular_base(self, landmarks):
        alvo = limitar(landmarks[0].x * 180)
        self._base_suave = suavizar(self._base_suave, alvo, self.fator_suavizacao)
        return round(self._base_suave)

    @staticmethod
    def calcular_ombro(landmarks):
        return round(limitar(landmarks[0].y * 180))

    @staticmethod
    def calcular_cotovelo(landmarks):
        # A curvatura do dedo medio (0-9-12) controla o cotovelo.
        pulso, base_dedo, ponta_dedo = landmarks[0], landmarks[9], landmarks[12]
        vetor_a = (pulso.x - base_dedo.x, pulso.y - base_dedo.y)
        vetor_b = (ponta_dedo.x - base_dedo.x, ponta_dedo.y - base_dedo.y)
        produto = vetor_a[0] * vetor_b[0] + vetor_a[1] * vetor_b[1]
        tamanho_a = (vetor_a[0] ** 2 + vetor_a[1] ** 2) ** 0.5
        tamanho_b = (vetor_b[0] ** 2 + vetor_b[1] ** 2) ** 0.5
        if not tamanho_a or not tamanho_b:
            return 90
        cosseno = max(-1, min(1, produto / (tamanho_a * tamanho_b)))
        return round(limitar(180 - math.degrees(math.acos(cosseno))))

    @staticmethod
    def calcular_garra(pinca_ativa):
        return 0 if pinca_ativa else 90

    def calcular_angulos(self, landmarks, pinca_ativa):
        return {
            "base": self.calcular_base(landmarks),
            "ombro": self.calcular_ombro(landmarks),
            "cotovelo": self.calcular_cotovelo(landmarks),
            "garra": self.calcular_garra(pinca_ativa),
        }

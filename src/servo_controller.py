from src.utils import distancia_2d, limitar, suavizar


# Estes limites devem acompanhar MIN_OMBRO e MAX_OMBRO do sketch Arduino.
MIN_OMBRO = 15
MAX_OMBRO = 165

# Tamanho aparente normalizado da palma. Ajuste estes valores no ambiente real:
# menor = mao mais distante da camera; maior = mao mais proxima da camera.
TAMANHO_PALMA_LONGE = 0.16
TAMANHO_PALMA_PERTO = 0.36


class ServoController:
    """Converte landmarks e gestos em angulos, sem acessar hardware."""

    def __init__(self, fator_suavizacao=0.1):
        self.fator_suavizacao = fator_suavizacao
        self._base_suave = 90
        self._ombro_suave = 90

    def calcular_base(self, landmarks):
        alvo = limitar(landmarks[0].x * 180)
        self._base_suave = suavizar(self._base_suave, alvo, self.fator_suavizacao)
        return round(self._base_suave)

    @staticmethod
    def estimar_proximidade(landmarks):
        """Estima a proximidade pela escala aparente e rigida da palma.

        A medida usa comprimento e largura da palma, que permanecem estaveis
        durante os gestos. Como o tamanho projetado varia aproximadamente com
        1/distancia, a normalizacao e feita no inverso do tamanho aparente.
        Retorna 0 para a mao distante e 1 para a mao proxima.
        """
        comprimento_palma = distancia_2d(landmarks[0], landmarks[9])
        largura_palma = distancia_2d(landmarks[5], landmarks[17])
        tamanho_aparente = (comprimento_palma + largura_palma) / 2

        if tamanho_aparente <= 0:
            return 0.0

        distancia_relativa = 1 / tamanho_aparente
        distancia_longe = 1 / TAMANHO_PALMA_LONGE
        distancia_perto = 1 / TAMANHO_PALMA_PERTO
        proximidade = (
            (distancia_relativa - distancia_longe)
            / (distancia_perto - distancia_longe)
        )
        return limitar(proximidade, 0.0, 1.0)

    def calcular_ombro(self, landmarks):
        proximidade = self.estimar_proximidade(landmarks)
        alvo = MIN_OMBRO + proximidade * (MAX_OMBRO - MIN_OMBRO)
        alvo = limitar(alvo, MIN_OMBRO, MAX_OMBRO)
        self._ombro_suave = suavizar(
            self._ombro_suave,
            alvo,
            self.fator_suavizacao,
        )
        return round(limitar(self._ombro_suave, MIN_OMBRO, MAX_OMBRO))

    @staticmethod
    def calcular_cotovelo(landmarks):
        # Mantem o antigo controle do ombro: posicao vertical do pulso.
        return round(limitar(landmarks[0].y * 180))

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

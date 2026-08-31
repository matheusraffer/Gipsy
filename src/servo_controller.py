from src.utils import distancia_2d, suavizar

# Tamanho aparente normalizado da palma. Ajuste estes valores no ambiente real:
# menor = mao mais distante da camera; maior = mao mais proxima da camera.
# A faixa foi calibrada para a mao controlar o ombro sem precisar ficar muito
# proxima da camera.
TAMANHO_PALMA_LONGE = 0.08
TAMANHO_PALMA_PERTO = 0.20


class ServoController:
    """Converte landmarks e gestos em angulos, sem acessar hardware."""

    def __init__(self, fator_suavizacao=0.1):
        self.fator_suavizacao = fator_suavizacao
        self._base_suave = 90
        self._ombro_suave = 90

    @staticmethod
    def limitar_angulo(angulo):
        """Mantem o comando no intervalo valido do servo (0 a 180 graus)."""
        return max(0, min(180, angulo))

    def calcular_base(self, landmarks):
        alvo = (1 - landmarks[0].x) * 180
        self._base_suave = suavizar(self._base_suave, alvo, self.fator_suavizacao)
        return round(self.limitar_angulo(self._base_suave))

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
        return max(0.0, min(1.0, proximidade))

    def calcular_ombro(self, landmarks):
        proximidade = self.estimar_proximidade(landmarks)
        alvo = proximidade * 180
        self._ombro_suave = suavizar(
            self._ombro_suave,
            alvo,
            self.fator_suavizacao,
        )
        return round(self.limitar_angulo(self._ombro_suave))

    @staticmethod
    def calcular_cotovelo(landmarks):
        return round(
            ServoController.limitar_angulo((1 - landmarks[0].y) * 180)
        )

    @staticmethod
    def calcular_garra(pinca_ativa):
        return 180 if pinca_ativa else 0

    def calcular_angulos(self, landmarks, pinca_ativa):
        return {
            "base": self.calcular_base(landmarks),
            "ombro": self.calcular_ombro(landmarks),
            "cotovelo": self.calcular_cotovelo(landmarks),
            "garra": self.calcular_garra(pinca_ativa),
        }

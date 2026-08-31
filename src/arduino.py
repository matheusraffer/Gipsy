import serial


class ArduinoController:
    """Envia os angulos do braco para o Arduino pela porta serial."""

    def __init__(self, porta="COM20", baudrate=115200):
        self.porta = porta
        self.baudrate = baudrate
        self.serial = None

    def conectar(self):
        try:
            self.serial = serial.Serial(self.porta, self.baudrate, timeout=1)
        except serial.SerialException as erro:
            raise ConnectionError(
                f"Nao foi possivel abrir {self.porta}. Feche o Monitor Serial, "
                "a IDE do Arduino ou outro programa que esteja usando a porta "
                "e reinicie o programa."
            ) from erro

    def enviar(self, angulos):
        """Envia: base,ombro,cotovelo,garra\\n"""
        if self.serial is None or not self.serial.is_open:
            raise ConnectionError("Arduino nao esta conectado.")

        mensagem = (
            f"{int(angulos['base'])},"
            f"{int(angulos['ombro'])},"
            f"{int(angulos['cotovelo'])},"
            f"{int(angulos['garra'])}\n"
        )
        self.serial.write(mensagem.encode("ascii"))

    def fechar(self):
        if self.serial is not None and self.serial.is_open:
            self.serial.close()

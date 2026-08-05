class Arduino:
    """Envia valores pela porta serial; nao conhece camera ou landmarks."""

    def __init__(self, porta, baudrate=9600, timeout=1):
        import serial
        self._serial = serial.Serial(porta, baudrate, timeout=timeout)

    def enviar(self, valor):
        self._serial.write(f"{int(valor)}\\n".encode("utf-8"))

    def fechar(self):
        if self._serial.is_open:
            self._serial.close()

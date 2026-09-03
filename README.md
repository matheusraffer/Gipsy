# 🤖 GIPSY — Braço Robótico Controlado por Movimentos

## 📌 Identificação

**Projeto:** GIPSY — Braço Robótico para Acessibilidade

**Integrantes:**

* Matheus Rafael Fernandes
* Kauan Santos Da Hora
* Murilo Aristmunho Goulart

---

## 📖 Descrição

O **GIPSY** é um projeto de desenvolvimento de um protótipo de braço robótico voltado à acessibilidade e à interação entre seres humanos e sistemas robóticos.

A proposta do projeto é criar um braço robótico capaz de ser controlado por meio da **captura de movimentos das mãos utilizando uma webcam**. Um programa desenvolvido em Python identifica a mão do usuário e interpreta determinados movimentos e gestos, transformando essas informações em comandos para um Arduino.

O sistema utiliza visão computacional para reconhecer a posição e os movimentos da mão. Esses dados são processados pelo software e enviados através da comunicação serial para o Arduino, que controla os servomotores responsáveis pelos movimentos do braço robótico.

O protótipo será construído utilizando uma estrutura de **MDF cortada a laser**, baseada em um modelo de braço robótico compatível com micro servomotores. O braço será instalado sobre uma base com quatro rodas, permitindo uma estrutura móvel para o protótipo.

O projeto busca demonstrar como tecnologias como **visão computacional, robótica e programação** podem ser utilizadas no desenvolvimento de soluções voltadas à acessibilidade.

---

## ⚙️ Funcionamento do Sistema

O funcionamento geral do projeto pode ser representado da seguinte forma:

```text
Webcam
   ↓
Captura da mão
   ↓
Python + OpenCV + MediaPipe
   ↓
Reconhecimento de posição e gestos
   ↓
Conversão para ângulos dos servos
   ↓
Comunicação Serial
   ↓
Arduino
   ↓
Servomotores
   ↓
Braço Robótico
```

A webcam captura os movimentos da mão do usuário. O programa utiliza o MediaPipe para identificar os **landmarks**, ou pontos de referência da mão.

A partir dessas informações, o sistema interpreta comandos como:

* Movimento da mão para a esquerda e direita → movimentação da **base do braço**.
* Aproximação ou afastamento da mão em relação à webcam → movimentação do **ombro**, permitindo que o braço avance ou recue.
* Gestos específicos da mão → controle das demais articulações.
* Fechamento da mão → fechamento da **garra**.
* Abertura da mão → abertura da **garra**.

Os valores calculados pelo programa são enviados para o Arduino, responsável por controlar os servomotores.

---

## 🧰 Tecnologias Utilizadas

### Hardware

* Arduino
* 4 micro servomotores
* Protoboard
* Jumpers
* Joysticks para testes e calibração dos servos
* Capacitores de 100 µF
* Webcam do notebook
* Estrutura em MDF cortada a laser
* Parafusos e elementos de fixação
* Base com quatro rodas

### Software

* Python
* Arduino IDE
* Visual Studio Code
* Git
* GitHub

### Bibliotecas

* OpenCV
* MediaPipe
* NumPy
* PySerial

### Linguagens

* Python
* C++

### Tecnologias e conceitos

* Visão computacional
* Reconhecimento de movimentos
* Detecção de mãos
* Comunicação serial
* Controle de servomotores
* Robótica
* Controle de versão com Git e GitHub

---

## 📂 Estrutura do Projeto

A parte de software do projeto está organizada em módulos para separar as diferentes responsabilidades do sistema:

```text
GIPSY/
│
├── camera.py
├── hand_detection.py
├── servo_controller.py
├── robot.py
├── arduino.py
├── main.py
│
├── firmware/
│   └── robot_arm/
│       └── robot_arm.ino
|
└── README.md
```

### `camera.py`

Responsável pela captura das imagens utilizando a webcam.

### `hand_detection.py`

Responsável pela detecção da mão e pela obtenção dos landmarks utilizando o MediaPipe.

### `servo_controller.py`

Responsável por converter os dados obtidos através dos movimentos da mão em valores de controle para os servomotores.

Também é responsável por aplicar limites e suavização aos movimentos.

### `robot.py`

Responsável por organizar a lógica geral do controle do braço robótico.

### `arduino.py`

Responsável pela comunicação serial entre o programa Python e o Arduino.

### `main.py`

Arquivo principal responsável por iniciar e integrar os diferentes módulos do sistema.

### `robot_arm.ino`

Sketch executado no Arduino.

Recebe os comandos enviados pelo Python e controla os servomotores do braço robótico.

---

## 🚀 Status do Desenvolvimento

### ✅ Funcionalidades já implementadas

* [x] Estrutura inicial do projeto em Python.
* [x] Captura de imagem através da webcam.
* [x] Testes com OpenCV.
* [x] Detecção da mão utilizando MediaPipe.
* [x] Identificação dos landmarks da mão.
* [x] Espelhamento da câmera para tornar o controle mais intuitivo.
* [x] Desenvolvimento da lógica para interpretar a posição da mão.
* [x] Controle da base do braço utilizando o movimento horizontal da mão.
* [x] Comunicação serial entre Python e Arduino.
* [x] Testes de envio de dados para o Arduino.
* [x] Testes individuais dos micro servomotores.
* [x] Desenvolvimento de um sketch de calibração utilizando dois joysticks.
* [x] Monitoramento dos ângulos dos quatro servos através do Monitor Serial.
* [x] Definição do modelo mecânico do braço robótico.
* [x] Preparação do arquivo para corte a laser em MDF.

### 🔄 Em desenvolvimento

* [ ] Ajuste definitivo do controle do ombro utilizando a aproximação e o afastamento da mão em relação à webcam.
* [ ] Ajuste dos limites reais de movimento de cada servo.
* [ ] Calibração das articulações do braço.
* [ ] Implementação e refinamento dos gestos de controle.
* [ ] Integração completa entre visão computacional e os quatro servos.

### 📋 Próximos passos

* [ ] Realizar o corte das peças em MDF.
* [ ] Montar fisicamente o braço robótico.
* [ ] Instalar os quatro servomotores na estrutura.
* [ ] Definir a alimentação externa dos servos.
* [ ] Realizar testes com todos os servos funcionando simultaneamente.
* [ ] Ajustar os limites de segurança de cada articulação.
* [ ] Integrar completamente o software ao braço físico.
* [ ] Construir a base com quatro rodas.
* [ ] Organizar a fiação e os componentes eletrônicos.
* [ ] Realizar testes completos do protótipo.

---

## 🔌 Esquema de Comunicação

Durante o desenvolvimento, a comunicação entre o notebook e o Arduino é realizada através de USB.

```text
Notebook
   │
   │ USB / Comunicação Serial
   ▼
Arduino
   │
   ├── Servo 1 → Base
   ├── Servo 2 → Ombro
   ├── Servo 3 → Cotovelo
   └── Servo 4 → Garra
```

Os servos podem utilizar uma fonte externa de 5 V, enquanto o Arduino permanece conectado ao notebook através do cabo USB.

Quando utilizada alimentação externa para os servos, é necessário utilizar um **GND comum** entre a fonte dos servos e o Arduino.

```text
Notebook
   │
   │ USB
   ▼
Arduino
   │
   │ Sinais de controle
   ▼
Servomotores

Fonte externa 5V
   │
   ├── Alimentação dos servos
   │
   └── GND ───────── Arduino GND
```

Um capacitor de **100 µF** pode ser utilizado entre os terminais positivo e negativo da alimentação dos servos para auxiliar na estabilidade durante os testes.

---

## ▶️ Instruções de Execução

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd GIPSY
```

### 2. Criar um ambiente virtual

No Windows:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
.venv\Scripts\activate
```

### 3. Instalar as bibliotecas

```bash
pip install opencv-python mediapipe numpy pyserial
```

### 4. Conectar o Arduino

Conecte o Arduino ao computador através de um cabo USB.

Verifique qual porta serial foi atribuída ao Arduino, por exemplo:

```text
COM3
COM4
COM16
```

Configure a porta correta no arquivo responsável pela comunicação serial.

### 5. Enviar o código para o Arduino

Abra o arquivo:

```text
arduino/robot_arm.ino
```

Na Arduino IDE:

1. Selecione o modelo correto da placa.
2. Selecione a porta correta em **Ferramentas → Porta**.
3. Clique em **Enviar**.

### 6. Executar o projeto

Com o ambiente virtual ativado, execute:

```bash
python main.py
```

A webcam deverá ser aberta e o sistema começará a detectar a mão.

Para encerrar o programa, utilize a tecla definida no código.

---

## 🧪 Calibração dos Servos

Antes da montagem definitiva do braço, foi desenvolvido um sketch específico para testar os limites dos quatro servos.

Dois joysticks são utilizados para controlar os quatro movimentos:

| Entrada | Controle |
| ------- | -------- |
| A0      | Base     |
| A1      | Ombro    |
| A2      | Cotovelo |
| A3      | Garra    |

Durante a calibração, os ângulos dos quatro servos são exibidos no Monitor Serial.

Exemplo:

```text
Base: 90.0 graus | Ombro: 90.0 graus | Cotovelo: 90.0 graus | Garra: 90.0 graus
```

Os limites finais de cada servo serão definidos de acordo com as restrições físicas do braço robótico após a montagem.

---

## ⚠️ Cuidados

* Não alimentar vários servos diretamente pelo regulador do Arduino.
* Verificar a corrente disponível na fonte utilizada para os servos.
* Utilizar alimentação adequada para os micro servomotores.
* Garantir que o **GND da fonte externa esteja conectado ao GND do Arduino**.
* Não permitir que as articulações ultrapassem seus limites mecânicos.
* Calibrar os ângulos antes de executar o braço completamente montado.

---

## 📚 Referências

* [Arduino](https://www.arduino.cc/)
* [OpenCV](https://opencv.org/)
* [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/guide)
* [Python](https://www.python.org/)
* [GitHub](https://github.com/)

---

## 🎯 Objetivo Final

O objetivo final do GIPSY é apresentar um protótipo funcional capaz de integrar **robótica e visão computacional**, permitindo o controle de um braço robótico através dos movimentos das mãos.

O projeto busca demonstrar, de forma prática, como recursos tecnológicos podem ser utilizados no desenvolvimento de soluções inovadoras e acessíveis.

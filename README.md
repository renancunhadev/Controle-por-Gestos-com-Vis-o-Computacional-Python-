# 🎮 Controle por Gestos com Visão Computacional (Python)

Este projeto transforma a **webcam em um controle de jogo**, utilizando **Visão Computacional** e **Inteligência Artificial** para reconhecer gestos da mão em tempo real e convertê-los em **comandos de teclado**.

O objetivo é demonstrar, de forma prática e didática, como funciona uma **Interface Homem–Computador (IHC)** baseada em visão computacional.

---

## 📌 Visão Geral

O sistema funciona como um tradutor:

> **Gestos da mão → processamento de imagem → decisão lógica → comando de teclado → jogo**

Não há integração direta com o jogo. O sistema apenas **simula teclas do teclado**, o que permite controlar qualquer jogo ou aplicação que aceite entradas de teclado.

---

## 🧠 Tecnologias Utilizadas

### 🔹 Python

Linguagem principal do projeto. Responsável por orquestrar câmera, visão computacional, lógica e automação.

### 🔹 OpenCV (`opencv-python`)

* Captura o vídeo da webcam
* Manipula frames (imagem por imagem)
* Exibe a janela com a visualização da câmera

### 🔹 MediaPipe (`mediapipe`)

* Biblioteca de IA da Google
* Detecta mãos em tempo real
* Retorna **21 pontos (landmarks)** da mão
* Permite reconhecer gestos a partir de coordenadas

### 🔹 PyAutoGUI (`pyautogui`)

* Simula entradas do teclado
* Envia comandos como `seta direita` e `seta esquerda`
* Permite controlar jogos e aplicações

---

## 🗂️ Estrutura do Projeto

```text
controle-por-gestos/
│
├── camera.py                     # Teste da webcam
├── detectar_mao.py               # Detecção da mão com MediaPipe
├── gesto.py                      # Lógica de reconhecimento do gesto
├── controle_com_visualizacao.py  # Controle do jogo + visualização
└── README.md                     # Documentação do projeto
```

---

## ⚙️ Instalação e Configuração

### 1️⃣ Instalar o Python

Recomendado:

* **Python 3.10 ou 3.11**

Verifique:

```bash
python --version
```

---

### 2️⃣ Criar o ambiente do projeto

```bash
mkdir controle-por-gestos
cd controle-por-gestos
```

(Opcional, mas recomendado)

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Instalar as bibliotecas

```bash
pip install opencv-python mediapipe==0.10.9 pyautogui
```

---

## 📷 Etapa 1 — Teste da Webcam (`camera.py`)

Antes de qualquer IA, a câmera precisa funcionar.

```python
import cv2

camera = cv2.VideoCapture(0)

while True:
    sucesso, frame = camera.read()
    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

camera.release()
cv2.destroyAllWindows()
```

Se a imagem aparecer, a webcam está pronta.

---

## ✋ Etapa 2 — Detecção da Mão (`detectar_mao.py`)

Aqui o MediaPipe detecta a mão e desenha os **21 pontos (landmarks)**.

```python
import cv2
import mediapipe as mp

mp_maos = mp.solutions.hands
maos = mp_maos.Hands()
desenho = mp.solutions.drawing_utils

camera = cv2.VideoCapture(0)

while True:
    sucesso, frame = camera.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultado = maos.process(rgb)

    if resultado.multi_hand_landmarks:
        for mao in resultado.multi_hand_landmarks:
            desenho.draw_landmarks(frame, mao, mp_maos.HAND_CONNECTIONS)

    cv2.imshow("Detecção de Mão", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

camera.release()
cv2.destroyAllWindows()
```

---

## 🧠 Etapa 3 — Reconhecimento do Gesto (`gesto.py`)

O gesto é reconhecido comparando dois pontos do **dedo indicador**:

* **Ponta** → landmark 8
* **Base** → landmark 6

Se a ponta estiver acima da base → dedo levantado.

```python
indicador_ponta = mao.landmark[8]
indicador_base = mao.landmark[6]

if indicador_ponta.y < indicador_base.y:
    status = "ACELERAR"
else:
    status = "FREAR"
```

---

## 🎮 Etapa 4 — Controle do Jogo com Visualização

Arquivo principal do projeto:

```text
controle_com_visualizacao.py
```

### Funcionalidades:

* Detecta a mão
* Desenha os pontos na tela
* Reconhece o gesto
* Envia comandos de teclado
* Mostra feedback visual

### Mapeamento de gestos:

| Gesto               | Ação     | Tecla |
| ------------------- | -------- | ----- |
| Indicador levantado | Acelerar | →     |
| Indicador abaixado  | Frear    | ←     |

(O código completo está no arquivo principal)

---

## ▶️ Como Executar

1. Abra o **jogo** (em foco)
2. No terminal, execute:

```bash
python controle_com_visualizacao.py
```

3. A janela da câmera será aberta
4. Use a mão para controlar o jogo
5. Pressione **ESC** para encerrar

---

## 🧪 Testes Recomendados

Antes do jogo:

* Teste no **Bloco de Notas**
* Verifique se as teclas são simuladas corretamente

---

## 🚀 Possíveis Melhorias

* Filtro de ruído (média móvel)
* Reconhecimento de mais gestos
* Controle analógico (intensidade)
* Emulação de joystick
* Interface gráfica
* Organização em classes

---

## 📚 Conceitos Aprendidos

* Visão Computacional
* Processamento de imagem em tempo real
* Detecção de landmarks
* Interface Homem–Computador
* Automação de teclado
* Integração de múltiplas bibliotecas

---

## 🏁 Conclusão

Este projeto demonstra, de forma prática, como **IA e Visão Computacional** podem ser usadas para criar interfaces naturais entre humanos e máquinas.

É um projeto ideal para:

* Portfólio
* GitHub
* Estudos em IA
* Projetos acadêmicos

---

**Autor:** Renan Cunha
**Tecnologias:** Python · OpenCV · MediaPipe · PyAutoGUI

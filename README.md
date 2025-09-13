# Detector de Latidos com Teachable Machine

**Disciplina:** Tópicos Avançados de Inteligência Computacional  
**Professor:** Cleber Zanchettin  
**Aluno:** Eduardo Carvalho Pinzon

## 📋 Descrição do Projeto

Este projeto foi desenvolvido como exercício da disciplina, com o objetivo de criar uma aplicação simples que utiliza um modelo treinado no Teachable Machine para tomar decisões no fluxo da aplicação.

A aplicação utiliza um modelo TensorFlow Lite treinado com Teachable Machine para detectar latidos de cachorro em tempo real a partir do microfone. Quando um latido é detectado, uma notificação é automaticamente enviada via Telegram.

## ⚡ Funcionalidades

- Classificação de áudio em tempo real usando modelo TFLite
- Detecta "Latido de cachorro" vs "Ruído de fundo"
- Envia alertas via Telegram ao detectar latidos
- Seleção configurável do dispositivo de áudio
- Processamento em tempo real com baixa latência

## 📦 Requisitos

- Python 3.12+
- pip
- TensorFlow Lite
- sounddevice
- numpy
- Token do Bot do Telegram (definido na variável de ambiente `TELEGRAM_TOKEN`)

## 🚀 Instalação

1. Clone este repositório:
```bash
git clone <url-do-repositorio>
cd detector-latidos-teachable-machine
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure o token do Telegram:
```bash
export TELEGRAM_TOKEN=seu_token_aqui
```

## 📖 Como Usar

1. **Prepare o modelo:**
   - Exporte seu modelo treinado (`soundclassifier_with_metadata.tflite`) do Teachable Machine
   - Baixe também o arquivo de labels (`labels.txt`)
   - Coloque ambos os arquivos na raiz do projeto

2. **Configure o dispositivo de áudio:**
   - Para ver os dispositivos disponíveis: `python -m sounddevice`
   - Altere o `DEVICE_ID` em `barking_detector.py` se necessário

3. **Execute o detector:**
```bash
python barking_detector.py
```

4. **Teste o sistema:**
   - O sistema começará a monitorar o áudio em tempo real
   - Quando detectar um latido, enviará uma notificação via Telegram

## ⚙️ Configuração Avançada

### Ajuste de Sensibilidade
Você pode ajustar o limiar de detecção alterando o valor em `barking_detector.py`:
```python
# Ajuste conforme necessário (valor entre 0 e 1)
if prediction_score > 0.51:
    # Latido detectado
```

### Seleção de Dispositivo de Áudio
Para alterar o microfone utilizado:
1. Execute `python -m sounddevice` para listar os dispositivos
2. Altere a variável `DEVICE_ID` no script principal

## 📁 Estrutura de Arquivos

```
detector-latidos-teachable-machine/
├── barking_detector.py              # Script principal de detecção
├── utils/
│   └── telegramMessage.py          # Utilitário para envio de mensagens
├── soundclassifier_with_metadata.tflite  # Modelo treinado
├── labels.txt                      # Labels das classes
├── requirements.txt                # Dependências do projeto
└── README.md                      # Este arquivo
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.12+** - Linguagem de programação
- **TensorFlow Lite** - Execução do modelo de machine learning
- **Teachable Machine** - Treinamento do modelo de classificação de áudio
- **sounddevice** - Captura de áudio em tempo real
- **numpy** - Processamento numérico
- **Telegram Bot API** - Envio de notificações

## 🎯 Como Funciona

1. O sistema captura áudio continuamente do microfone selecionado
2. O áudio é processado em janelas de tempo definidas
3. Cada janela é classificada pelo modelo TensorFlow Lite
4. Se a confiança da predição para "latido" exceder o limiar, uma notificação é enviada
5. O processo continua em loop até ser interrompido

## 🤝 Contribuições

Este é um projeto acadêmico desenvolvido para fins educacionais. Sugestões e melhorias são bem-vindas!

## 📄 Licença

Projeto desenvolvido para fins educacionais na disciplina de Tópicos Avançados de Inteligência Computacional.

## 📧 Contato

**Eduardo Carvalho Pinzon**  
Disciplina: Tópicos Avançados de Inteligência Computacional  
Professor: Cleber Zanchettin

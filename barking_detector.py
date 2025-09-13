import sounddevice
import numpy
import queue

from tensorflow.lite.python.interpreter import Interpreter

from utils.telegramMessage import enviar_mensagem_telegram

#Disciplina - Topicos Avançados de Int.Computacional - Prof. Cleber Zanchettin
#Aluno - Eduardo Carvalho Pinzon
#Exercício - Fazer um exercício usando o Teachable Machine Google (https://teachablemachine.withgoogle.com/)
# integrado em alguma aplicação (simples), usando o modelo treinado (imagem, som ou pose)
# para tomar alguma decisão no fluxo da aplicação.

#Modelo Treinado Exportado do Teachable Machine e configurações
MODEL = 'soundclassifier_with_metadata.tflite'
LABELS = 'labels.txt'
DEVICE_ID = 0 #ID do dispositivo de áudio

#Integração com o modelo treinado
soundInterpreter = Interpreter(model_path=MODEL)
soundInterpreter.allocate_tensors()

#Carregando as especificações dos dados de entrada e saida
input_espec = soundInterpreter.get_input_details()
output_espec = soundInterpreter.get_output_details()

#Carregando as labels
with open(LABELS, 'r') as f:
    labels = f.read().splitlines()
print(labels)

detected_audio_queue = queue.Queue()
#Detecção do dispositivo de áudio
print('\n--- Iniciando Identificar de Latidos ---\n')

def sound_callback(indata, frames, time, status):
    if status:
        print(status)
    detected_audio_queue.put(indata.copy())

with sounddevice.InputStream(device=DEVICE_ID, channels=1, samplerate=16000, blocksize=44032, callback=sound_callback):
    print('\n--- Iniciando detecção de sons ---\n')
    while True:
        #Obtendo o áudio detectado
        audio_chunk = detected_audio_queue.get()
        audio_input = audio_chunk.astype(numpy.float32).flatten()

        #Realizando a predição
        soundInterpreter.set_tensor(input_espec[0]['index'], [audio_input])
        soundInterpreter.invoke()
        result = soundInterpreter.get_tensor(output_espec[0]['index'])

        #Obtendo a label e a pontuação da predição
        prediction_label = labels[numpy.argmax(result[0])]
        prediction_score = result[0][numpy.argmax(result[0])]

        #Mostrando o resultado da predição
        if prediction_score > 0.51:
            print(f'Detecção: {prediction_label} (Score: {prediction_score:.2f})')
            if prediction_label == '1 Dog barking':
                enviar_mensagem_telegram("Atenção! Foi detectado que seu cachorro está latindo!")


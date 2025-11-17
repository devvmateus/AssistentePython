from random import randint
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os 
import sys
import so_funcoes
from noticias_funcoes import ultimas_noticias

def cria_audio(audio, mensagem):
    tts = gTTS(mensagem, lang="pt-br")
    tts.save(audio)
    playsound(audio)
    os.remove(audio)

def executa_comandos(acao):
    if "fechar assistente" in acao:
        sys.exit()
    elif "horas" in acao:
        cria_audio("dados/mensagem.mp3", so_funcoes.verifica_hora())
    elif "desligar computador" in acao and "uma hora" in acao:
        so_funcoes.desliga_computador_uma_hora()
    elif "desligar computador" in acao and "meia hora" in acao:
        so_funcoes.desliga_computador_meia_hora()
    elif "cancelar desligamento" in acao:
        so_funcoes.cancela_desligamento()
    elif "notícia" in acao.lower():
        noticias = ultimas_noticias()
        texto = "Aqui estão as últimas notícias: " + " ".join(noticias)
        cria_audio("dados/mensagens.mp3", texto)

def pede_nome():
    recon = sr.Recognizer()
    with sr.Microphone() as source:
        print("Diga seu nome:")
        audio = recon.listen(source)
        try:
            nome = recon.recognize_google(audio, language="pt-br")
            nome = nome.strip().title()
            print("Nome reconhecido:", nome)
            return nome
        except sr.UnknownValueError:
            cria_audio("dados/erro_nome.mp3", "Desculpe, não entendi seu nome. Pode repetir?")
            return pede_nome()
        except sr.RequestError:
            cria_audio("dados/erro_conexao.mp3", "Erro de conexão. Tente novamente mais tarde.")
            return "Usuário"
        

def monitora_audio():
    recon = sr.Recognizer()
    with sr.Microphone() as source:
        while True:
            print("Diga alguma coisa")
            audio = recon.listen(source)
            try:
                mensagem = recon.recognize_google(audio, language="pt-br")
                mensagem = mensagem.lower()
                print("Você disse:", mensagem)
                executa_comandos(mensagem)
                break
            except sr.UnknownValueError:
                pass
            except sr.RequestError:
                 return mensagem
        
def main():
    cria_audio("dados/mensagem.mp3", "Olá, sou Ana. Em que posso lhe ajudar?")
    cria_audio("dados/info_usuario.mp3", "Poderia me dizer o seu nome?")
    
    nome_usuario = pede_nome()
    cria_audio("dados/saudacao.mp3", f"Prazer em te conhecer, {nome_usuario}!")

    while True:
        monitora_audio()

main()

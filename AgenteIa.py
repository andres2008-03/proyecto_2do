from dotenv import load_dotenv as ld
import os 
from groq import Groq
class Agente:
    def __init__(self,api_key:str,modelo:str,prompt:str,tokens_max:int,historial:list,maquina:str,ruta_img:str,conexion:bool):
        self.__api_key=api_key
        self.__modelo=modelo
        self.__prompt=prompt
        self.__tokens=tokens_max
        self.__historial=historial
        self.__maquina=maquina
        self.__conexion=conexion
        self.__rutaimg=ruta_img
    def analizar_img(self)->str:
        pass
    def generar_rutina(self):
        pass
    def enviar_msg(self):
        pass
        
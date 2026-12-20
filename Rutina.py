from Ejercicio import Ejercicio
class Rutina():
    def __init__(
            self,
            id_rutina:int,
            nombre_rutina:str,enfoque_musculo:str,duracion:int,dificultad:str,fecha_creacion:str,calorias:float,lista_ejercicios:list,activa:bool,notas_entrenador:str):
        
        self.__id_rutina=id_rutina
        self.__nombre=nombre_rutina
        self.__enfoque=enfoque_musculo
        self.__duracion=duracion
        self.__diicultad=dificultad
        self.__lista_ejercicios=list(lista_ejercicios)
        self.__activa=activa
        self.__notas=notas_entrenador
        self.__calorias=calorias
        self.__notas=notas_entrenador

    def agregar_ej(self,ejercicio):
        self.__lista_ejercicios.append(ejercicio)
        return f"{ejercicio} agregado a la rutina"
    
    def eliminar_ej(self,id_ejercicio):
        self.__lista_ejercicios.pop(id_ejercicio)
        return f"{id_ejercicio} eliminado correctamente"
    
    def calcular_duracion(self)->int:
        a =Ejercicio(1,"ola","espalda","","",4,6,50,180)
        b=Ejercicio(2,"alo","pecho","","",4,8,60,210,"")
        self.__lista_ejercicios.append(a,b)
        print(self.__lista_ejercicios)

class Ejercicio:
    def __init__(self,id_ejer:int,nombre:str,grupo_muscular:str,musculo_sec:str,equipo:str,series:int,reps:int,peso_sugerido:int,descanso:float,intrucciones:str):
        self.__id_ejercicio=id_ejer
        self.__nombre=nombre
        self.__grupo_muscular=grupo_muscular
        self.__musculo_sec=musculo_sec
        self.__equipo=equipo
        self.__series=series
        self.__reps=reps
        self.__peso=peso_sugerido
        #descanso en segundos
        self.descanso=descanso
        self.__intrucciones=intrucciones

    #
    def cambiar_peso(self,peso_nuevo)->str:
        self.__peso=peso_nuevo
        return f"Peso cambiado a {self.__peso}"

    
    def mostrar_ins(self)->str:
        pass
from Rutina import Rutina
class Usuario:
    def __init__(self,id_usr,nombre,edad,nv_exp,objetivo,peso,altura,lesiones,acceso,genero):
        self.__id_user=id_usr
        self.__name=nombre
        self.__edad=edad
        self.__experiencia=nv_exp
        self.__objetivo=objetivo
        self.__peso=peso
        self.__altura=altura
        self.__lesiones=list(lesiones)
        self.__acceso=acceso
        self.__genero=genero
        self.rutinas=[]

    def imc(self):
        if self.__peso<0 or self.__altura<0:
            msg="El peso no puede ser negativo"
            return msg
        else:
            imc = self.__peso/self.__altura**2
            return f"Tu imc es de: {imc}"
        
    def cambiar_perfil(self,peso_nuevo,obj_nuevo):
        if peso_nuevo <0:
            msg="El peso no puede ser menor a cero"
            return msg
        else:
            self.__peso=peso_nuevo
            self.__objetivo=obj_nuevo
            return f"Tu peso actual es de: {peso_nuevo} y tu objetivo actual es de: {obj_nuevo}"
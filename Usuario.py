class Usuario:
    def __init__(self,id_usr,nombre,edad,nv_exp,objetivo,peso,altura,lesiones,acceso):
        self.__id_user=id_usr
        self.__name=nombre
        self.__edad=edad
        self.__experiencia=nv_exp
        self.__objetivo=objetivo
        self.__peso=peso
        self.__altura=altura
        self.__lesiones=list(lesiones)
        self.__acceso=acceso
    def imc(self):
        imc = self.__peso/self.__altura**2
        return f"Tu imc es de: {imc}"
    def cambiar_perfil(self,peso_nuevo,obj_nuevo):
        self.__peso=peso_nuevo
        self.__objetivo=obj_nuevo
        return f"Tu peso actual es de: {peso_nuevo} y tu objetivo actual es de: {obj_nuevo}"
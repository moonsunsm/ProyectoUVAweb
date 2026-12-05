"""Funciones auxiliares y clase de análisis de publicaciones."""

class ResumenPublicaciones:
    """Calcula estadísticas sencillas a partir de una lista de publicaciones."""

    def __init__(self, publicaciones):
        """Inicializa el resumen con una lista de publicaciones."""
        self.publicaciones = list(publicaciones)

    def contar_por_carrera(self):
        """Devuelve un diccionario con la cantidad por carrera."""
        cantidades = {}
        for publicacion in self.publicaciones:
            carrera = publicacion.career
            if carrera in cantidades:
                cantidades[carrera] += 1
            else:
                cantidades[carrera] = 1
        return cantidades

    def obtener_recientes(self, cantidad=5):
        """Devuelve una lista limitada de publicaciones recientes."""
        recientes = []
        for publicacion in self.publicaciones:
            if len(recientes) >= cantidad:
                break
            recientes.append(publicacion)
        return recientes


def contar_publicaciones(publicaciones):
    """Cuenta y devuelve la cantidad de publicaciones recibidas."""
    total = 0
    for publicacion in publicaciones:
        total += 1
    return total


def obtener_carreras(publicaciones):
    """Devuelve una lista ordenada de carreras sin duplicados."""
    carreras = []
    for publicacion in publicaciones:
        if publicacion.career not in carreras:
            carreras.append(publicacion.career)
    return sorted(carreras)

"""Implementacion de un arbol binario de busqueda."""


class Nodo:
    """Representa un nodo del arbol binario."""

    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


class ArbolBinarioBusqueda:
    """Arbol binario de busqueda con recorridos basicos."""

    def __init__(self):
        self.raiz = None

    def es_vacio(self):
        """Retorna True si el arbol no tiene nodos."""
        return self.raiz is None

    def insertar_nodo(self, x):
        """Inserta el valor x en el arbol."""
        nuevo_nodo = Nodo(x)

        if self.es_vacio():
            self.raiz = nuevo_nodo
            return

        nodo_actual = self.raiz

        while True:
            if x < nodo_actual.valor:
                if nodo_actual.izquierdo is None:
                    nodo_actual.izquierdo = nuevo_nodo
                    return
                nodo_actual = nodo_actual.izquierdo
            else:
                if nodo_actual.derecho is None:
                    nodo_actual.derecho = nuevo_nodo
                    return
                nodo_actual = nodo_actual.derecho

    def es_hoja(self, x):
        """Retorna True si x existe y es un nodo hoja."""
        nodo = self.buscar_x(x)

        if nodo is None:
            return False

        return nodo.izquierdo is None and nodo.derecho is None

    def buscar_x(self, x):
        """Busca el valor x y retorna el nodo encontrado o None."""
        nodo_actual = self.raiz

        while nodo_actual is not None:
            if x == nodo_actual.valor:
                return nodo_actual

            if x < nodo_actual.valor:
                nodo_actual = nodo_actual.izquierdo
            else:
                nodo_actual = nodo_actual.derecho

        return None

    def in_orden(self):
        """Retorna una lista con el recorrido inorden."""
        valores = []
        self._in_orden_recursivo(self.raiz, valores)
        return valores

    def _in_orden_recursivo(self, nodo, valores):
        if nodo is not None:
            self._in_orden_recursivo(nodo.izquierdo, valores)
            valores.append(nodo.valor)
            self._in_orden_recursivo(nodo.derecho, valores)

    def post_orden(self):
        """Retorna una lista con el recorrido postorden."""
        valores = []
        self._post_orden_recursivo(self.raiz, valores)
        return valores

    def _post_orden_recursivo(self, nodo, valores):
        if nodo is not None:
            self._post_orden_recursivo(nodo.izquierdo, valores)
            self._post_orden_recursivo(nodo.derecho, valores)
            valores.append(nodo.valor)

    def pre_orden(self):
        """Retorna una lista con el recorrido preorden."""
        valores = []
        self._pre_orden_recursivo(self.raiz, valores)
        return valores

    def _pre_orden_recursivo(self, nodo, valores):
        if nodo is not None:
            valores.append(nodo.valor)
            self._pre_orden_recursivo(nodo.izquierdo, valores)
            self._pre_orden_recursivo(nodo.derecho, valores)


if __name__ == "__main__":
    arbol = ArbolBinarioBusqueda()

    for numero in [50, 30, 70, 20, 40, 60, 80]:
        arbol.insertar_nodo(numero)

    print("Es vacio:", arbol.es_vacio())
    print("Buscar 40:", arbol.buscar_x(40) is not None)
    print("20 es hoja:", arbol.es_hoja(20))
    print("InOrden:", arbol.in_orden())
    print("PreOrden:", arbol.pre_orden())
    print("PostOrden:", arbol.post_orden())
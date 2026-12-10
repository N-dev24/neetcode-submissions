class LinkedList:
    
    def __init__(self):
        self.lista = []
    
    def get(self, index: int) -> int:
        if index >= len(self.lista) or index < 0:
            return -1
        
        return self.lista[index]

    def insertHead(self, val: int) -> None:
        self.lista.insert(0, val)

    def insertTail(self, val: int) -> None:
        self.lista.append(val)

    def remove(self, index: int) -> bool:
        if index < 0 or index >= len(self.lista):
            return False
        self.lista.pop(index)
        return True

    def getValues(self) -> List[int]:
        values = []
        for i in range(len(self.lista)):
            values.append(self.lista[i])
        
        return values

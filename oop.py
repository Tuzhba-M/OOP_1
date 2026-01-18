from typing import TypeVar, Generic, Optional, List, Iterator

T = TypeVar('T')

class Stack(Generic[T]):
    """Реализация стека (LIFO)"""
    
    def __init__(self) -> None:
        self._items: List[T] = []
    
    def push(self, item: T) -> None:
        """Добавить элемент в стек"""
        self._items.append(item)
    
    def pop(self) -> Optional[T]:
        """Удалить и вернуть верхний элемент стека"""
        if not self.is_empty():
            return self._items.pop()
        return None
    
    def peek(self) -> Optional[T]:
        """Посмотреть верхний элемент стека без удаления"""
        if not self.is_empty():
            return self._items[-1]
        return None
    
    def is_empty(self) -> bool:
        """Проверить, пуст ли стек"""
        return len(self._items) == 0
    
    def size(self) -> int:
        """Получить размер стека"""
        return len(self._items)
    
    def __str__(self) -> str:
        return f"Stack({self._items})"
    
    def __len__(self) -> int:
        return self.size()
    
    def __iter__(self) -> Iterator[T]:
        return iter(reversed(self._items))


class Queue(Generic[T]):
    """Реализация очереди (FIFO)"""
    
    def __init__(self) -> None:
        self._items: List[T] = []
    
    def enqueue(self, item: T) -> None:
        """Добавить элемент в очередь"""
        self._items.append(item)
    
    def dequeue(self) -> Optional[T]:
        """Удалить и вернуть первый элемент очереди"""
        if not self.is_empty():
            return self._items.pop(0)
        return None
    
    def front(self) -> Optional[T]:
        """Посмотреть первый элемент очереди без удаления"""
        if not self.is_empty():
            return self._items[0]
        return None
    
    def is_empty(self) -> bool:
        """Проверить, пуста ли очередь"""
        return len(self._items) == 0
    
    def size(self) -> int:
        """Получить размер очереди"""
        return len(self._items)
    
    def __str__(self) -> str:
        return f"Queue({self._items})"
    
    def __len__(self) -> int:
        return self.size()
    
    def __iter__(self) -> Iterator[T]:
        return iter(self._items)
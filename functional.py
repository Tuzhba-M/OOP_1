from typing import TypeVar, Generic, Optional, List, Dict, Any

T = TypeVar('T')

# Stack функциональная реализация
def create_stack() -> List[T]:
    """Создать новый стек"""
    return []

def stack_push(stack: List[T], item: T) -> List[T]:
    """Добавить элемент в стек"""
    stack.append(item)
    return stack

def stack_pop(stack: List[T]) -> Optional[T]:
    """Удалить и вернуть верхний элемент стека"""
    if not stack_is_empty(stack):
        return stack.pop()
    return None

def stack_peek(stack: List[T]) -> Optional[T]:
    """Посмотреть верхний элемент стека без удаления"""
    if not stack_is_empty(stack):
        return stack[-1]
    return None

def stack_is_empty(stack: List[T]) -> bool:
    """Проверить, пуст ли стек"""
    return len(stack) == 0

def stack_size(stack: List[T]) -> int:
    """Получить размер стека"""
    return len(stack)

# Queue функциональная реализация
def create_queue() -> List[T]:
    """Создать новую очередь"""
    return []

def queue_enqueue(queue: List[T], item: T) -> List[T]:
    """Добавить элемент в очередь"""
    queue.append(item)
    return queue

def queue_dequeue(queue: List[T]) -> Optional[T]:
    """Удалить и вернуть первый элемент очереди"""
    if not queue_is_empty(queue):
        return queue.pop(0)
    return None

def queue_front(queue: List[T]) -> Optional[T]:
    """Посмотреть первый элемент очереди без удаления"""
    if not queue_is_empty(queue):
        return queue[0]
    return None

def queue_is_empty(queue: List[T]) -> bool:
    """Проверить, пуста ли очередь"""
    return len(queue) == 0

def queue_size(queue: List[T]) -> int:
    """Получить размер очереди"""
    return len(queue)
from typing import List
from oop import Stack, Queue
import functional

def demonstrate_oop() -> None:
    """Демонстрация ООП реализации"""
    print("=== ООП реализация ===")
    
    # Стек
    print("\n1. Стек:")
    stack = Stack[int]()
    
    stack.push(1)
    stack.push(2)
    stack.push(3)
    
    print(f"Стек: {stack}")
    print(f"Размер: {stack.size()}")
    print(f"Верхний элемент: {stack.peek()}")
    print(f"Pop: {stack.pop()}")
    print(f"Стек после pop: {stack}")
    print(f"Пуст ли стек? {stack.is_empty()}")
    
    # Очередь
    print("\n2. Очередь:")
    queue = Queue[str]()
    
    queue.enqueue("Первый")
    queue.enqueue("Второй")
    queue.enqueue("Третий")
    
    print(f"Очередь: {queue}")
    print(f"Размер: {queue.size()}")
    print(f"Первый элемент: {queue.front()}")
    print(f"Dequeue: {queue.dequeue()}")
    print(f"Очередь после dequeue: {queue}")
    print(f"Пуста ли очередь? {queue.is_empty()}")


def demonstrate_functional() -> None:
    """Демонстрация функциональной реализации"""
    print("\n=== Функциональная реализация ===")
    
    # Стек
    print("\n1. Стек:")
    stack: List[int] = functional.create_stack()
    
    stack = functional.stack_push(stack, 1)
    stack = functional.stack_push(stack, 2)
    stack = functional.stack_push(stack, 3)
    
    print(f"Стек: {stack}")
    print(f"Размер: {functional.stack_size(stack)}")
    print(f"Верхний элемент: {functional.stack_peek(stack)}")
    print(f"Pop: {functional.stack_pop(stack)}")
    print(f"Стек после pop: {stack}")
    print(f"Пуст ли стек? {functional.stack_is_empty(stack)}")
    
    # Очередь
    print("\n2. Очередь:")
    queue: List[str] = functional.create_queue()
    
    queue = functional.queue_enqueue(queue, "Первый")
    queue = functional.queue_enqueue(queue, "Второй")
    queue = functional.queue_enqueue(queue, "Третий")
    
    print(f"Очередь: {queue}")
    print(f"Размер: {functional.queue_size(queue)}")
    print(f"Первый элемент: {functional.queue_front(queue)}")
    print(f"Dequeue: {functional.queue_dequeue(queue)}")
    print(f"Очередь после dequeue: {queue}")
    print(f"Пуста ли очередь? {functional.queue_is_empty(queue)}")


def compare_implementations() -> None:
    """Сравнение двух реализаций"""
    print("\n=== Сравнение реализаций ===")
    
    # ООП
    stack_oop = Stack[int]()
    for i in range(5):
        stack_oop.push(i)
    
    # Функциональная
    stack_func: List[int] = functional.create_stack()
    for i in range(5):
        stack_func = functional.stack_push(stack_func, i)
    
    print("ООП реализация:")
    print(f"  Стек: {stack_oop}")
    print(f"  Размер: {len(stack_oop)}")
    
    print("\nФункциональная реализация:")
    print(f"  Стек: {stack_func}")
    print(f"  Размер: {functional.stack_size(stack_func)}")


if __name__ == "__main__":
    demonstrate_oop()
    demonstrate_functional()
    compare_implementations()
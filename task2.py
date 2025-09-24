from collections import deque

def is_palindrome(s):
    # Видаляємо пробіли, переводимо в нижній регістр
    s = s.replace(" ", "").lower()
    
    d = deque()
    for char in s:
        d.append(char)
    
    # Перевіряємо, порівнюючи кінці
    while len(d) > 1:  # Поки більше 1 символу
        if d.popleft() != d.pop():  # Порівнюємо початок і кінець
            return False
    return True

# Приклад
print(is_palindrome("А роза упала на лапу Азора"))
print(is_palindrome("hello"))

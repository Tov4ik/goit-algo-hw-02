import queue
import time

# Черга
q = queue.Queue()

# Лічильник для унікальних заявок
request_id = 1

def generate_request():
    global request_id
    request = f"Заявка №{request_id}"  # Рядок з номером
    q.put(request)
    print(f"Згенеровано: {request}")
    request_id += 1

def process_request():
    if not q.empty():
        request = q.get()
        print(f"Оброблено: {request}")
    else:
        print("Черга порожня, нічого обробляти.")

# Головний цикл 
print("Починаємо імітацію сервісного центру...")
for _ in range(5):  # 5 циклів для демонстрації
    generate_request()  # Нова заявка
    time.sleep(1)       # Пауза 1 секунда
    process_request()   # Обробка
    time.sleep(1)

print("Імітація завершена.")

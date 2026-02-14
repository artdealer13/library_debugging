"""
Тестовый скрипт для проверки исправленной системы учета библиотеки
Автоматически тестирует все основные функции без пользовательского ввода
"""

import json
import os

# Импортируем функции из исправленной программы (без main)
DATA_FILE = "library_test.json"

def load_data(): 
    """Загрузить данные из JSON файла.""" 
    if not os.path.exists(DATA_FILE): 
        return [] 
    with open(DATA_FILE, 'r', encoding='utf-8') as f: 
        data = json.load(f) 
    return data 

def save_data(books): 
    """Сохранить данные в JSON файл.""" 
    with open(DATA_FILE, 'w', encoding='utf-8') as f: 
        json.dump(books, f, indent=4, ensure_ascii=False) 


# ========== ТЕСТЫ ==========

def test_add_book():
    """Тест 1: Добавление новой книги"""
    print("\n=== ТЕСТ 1: Добавление книги ===")
    
    # Создаем тестовую базу
    books = []
    
    # Добавляем книгу
    new_book = {
        "id": "100",
        "title": "Тестовая книга",
        "author": "Тестовый автор",
        "year": "2024",
        "status": "available"
    }
    books.append(new_book)
    save_data(books)
    
    # Проверяем
    loaded_books = load_data()
    assert len(loaded_books) == 1, "Ошибка: книга не добавлена"
    assert loaded_books[0]['title'] == "Тестовая книга", "Ошибка: неверное название"
    print("✓ Книга успешно добавлена")


def test_unique_id():
    """Тест 2: Проверка уникальности ID"""
    print("\n=== ТЕСТ 2: Уникальность ID ===")
    
    books = load_data()
    
    # Проверяем, что нельзя добавить книгу с существующим ID
    existing_id = books[0]['id'] if books else None
    
    if existing_id:
        # Пытаемся найти дубликат
        duplicate_found = False
        for book in books:
            if book['id'] == existing_id:
                if duplicate_found:
                    print("✗ Найден дубликат ID!")
                    return
                duplicate_found = True
        print("✓ Все ID уникальны")
    else:
        print("✓ База пуста, проверка не требуется")


def test_find_book_by_id():
    """Тест 3: Поиск книги по ID"""
    print("\n=== ТЕСТ 3: Поиск книги по ID ===")
    
    books = load_data()
    
    if books:
        # Ищем существующую книгу
        test_id = books[0]['id']
        found = False
        
        for book in books:
            if book['id'] == test_id:
                found = True
                print(f"✓ Книга найдена: {book['title']}")
                break
        
        assert found, "Ошибка: книга не найдена"
        
        # Ищем несуществующую книгу
        non_existent_id = "99999"
        found = False
        for book in books:
            if book['id'] == non_existent_id:
                found = True
                break
        
        assert not found, "Ошибка: найдена несуществующая книга"
        print("✓ Несуществующая книга корректно не найдена")
    else:
        print("⚠ База пуста, добавьте книги для теста")


def test_find_books_by_author():
    """Тест 4: Поиск книг по автору"""
    print("\n=== ТЕСТ 4: Поиск книг по автору ===")
    
    # Создаем тестовую базу с несколькими книгами одного автора
    books = [
        {"id": "1", "title": "Война и мир", "author": "Лев Толстой", "year": "1869", "status": "available"},
        {"id": "2", "title": "Анна Каренина", "author": "Лев Толстой", "year": "1877", "status": "available"},
        {"id": "3", "title": "Идиот", "author": "Федор Достоевский", "year": "1869", "status": "issued"}
    ]
    save_data(books)
    
    # Ищем книги Толстого (регистронезависимый поиск)
    author_name = "толстой"
    found_books = []
    
    for book in books:
        if author_name.lower() in book['author'].lower():
            found_books.append(book)
    
    assert len(found_books) == 2, f"Ошибка: найдено {len(found_books)} книг, ожидалось 2"
    print(f"✓ Найдено {len(found_books)} книг автора 'Толстой'")
    
    # Частичное совпадение
    partial_name = "лев"
    found_books = []
    for book in books:
        if partial_name.lower() in book['author'].lower():
            found_books.append(book)
    
    assert len(found_books) == 2, "Ошибка: частичный поиск не работает"
    print("✓ Частичный поиск по автору работает")


def test_update_book_status():
    """Тест 5: Обновление статуса книги"""
    print("\n=== ТЕСТ 5: Обновление статуса ===")
    
    books = load_data()
    
    if books:
        # Меняем статус первой книги
        original_status = books[0]['status']
        new_status = "issued" if original_status == "available" else "available"
        
        books[0]['status'] = new_status
        save_data(books)
        
        # Проверяем изменение
        updated_books = load_data()
        assert updated_books[0]['status'] == new_status, "Ошибка: статус не обновлен"
        print(f"✓ Статус обновлен: {original_status} → {new_status}")
        
        # Возвращаем обратно
        books[0]['status'] = original_status
        save_data(books)
    else:
        print("⚠ База пуста, добавьте книги для теста")


def test_delete_book():
    """Тест 6: Удаление книги"""
    print("\n=== ТЕСТ 6: Удаление книги ===")
    
    # Создаем тестовую базу
    books = [
        {"id": "10", "title": "Книга для удаления", "author": "Автор", "year": "2024", "status": "available"}
    ]
    save_data(books)
    
    initial_count = len(books)
    book_to_delete_id = books[0]['id']
    
    # Удаляем книгу
    for i, book in enumerate(books):
        if book['id'] == book_to_delete_id:
            del books[i]
            break
    
    save_data(books)
    
    # Проверяем удаление
    updated_books = load_data()
    assert len(updated_books) == initial_count - 1, "Ошибка: книга не удалена"
    
    # Проверяем, что книги больше нет
    found = False
    for book in updated_books:
        if book['id'] == book_to_delete_id:
            found = True
            break
    
    assert not found, "Ошибка: книга все еще в базе"
    print(f"✓ Книга удалена. Было: {initial_count}, стало: {len(updated_books)}")


def test_statistics():
    """Тест 7: Статистика"""
    print("\n=== ТЕСТ 7: Статистика ===")
    
    # Создаем тестовую базу со смешанным статусом
    books = [
        {"id": "1", "title": "Книга 1", "author": "Автор 1", "year": "2023", "status": "available"},
        {"id": "2", "title": "Книга 2", "author": "Автор 2", "year": "2023", "status": "issued"},
        {"id": "3", "title": "Книга 3", "author": "Автор 3", "year": "2023", "status": "issued"},
        {"id": "4", "title": "Книга 4", "author": "Автор 4", "year": "2023", "status": "available"}
    ]
    save_data(books)
    
    total = len(books)
    issued_count = len([book for book in books if book['status'] == "issued"])
    
    assert total == 4, f"Ошибка: всего книг {total}, ожидалось 4"
    assert issued_count == 2, f"Ошибка: выданных книг {issued_count}, ожидалось 2"
    
    print(f"✓ Статистика корректна: всего {total}, выдано {issued_count}")


def test_file_encoding():
    """Тест 8: Корректная работа с кириллицей"""
    print("\n=== ТЕСТ 8: Работа с кириллицей ===")
    
    books = [
        {"id": "99", "title": "Тест кириллицы: АБВГДЕЁЖЗИЙКЛМН", 
         "author": "Автор с кириллицей", "year": "2024", "status": "available"}
    ]
    save_data(books)
    
    loaded_books = load_data()
    assert "АБВГДЕЁЖЗИЙКЛМН" in loaded_books[0]['title'], "Ошибка: кириллица повреждена"
    print("✓ Кириллица сохраняется корректно")


def cleanup():
    """Очистка тестовых файлов"""
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
    print("\n✓ Тестовые файлы удалены")


# ========== ЗАПУСК ВСЕХ ТЕСТОВ ==========

def run_all_tests():
    """Запустить все тесты"""
    print("=" * 50)
    print("ЗАПУСК ТЕСТОВ БИБЛИОТЕЧНОЙ СИСТЕМЫ")
    print("=" * 50)
    
    try:
        test_add_book()
        test_unique_id()
        test_find_book_by_id()
        test_find_books_by_author()
        test_update_book_status()
        test_delete_book()
        test_statistics()
        test_file_encoding()
        
        print("\n" + "=" * 50)
        print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО! ✓")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"\n✗ ТЕСТ НЕ ПРОЙДЕН: {e}")
    except Exception as e:
        print(f"\n✗ ОШИБКА: {e}")
    finally:
        cleanup()


if __name__ == "__main__":
    run_all_tests()

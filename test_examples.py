# ПРИМЕРЫ ТЕСТОВ ДЛЯ ИЗУЧЕНИЯ

"""
Этот файл содержит различные подходы к тестированию программы
для ознакомления и изучения студентами
"""

# ============================================================
# ПОДХОД 1: Простые функции с assert
# ============================================================

def simple_test_example():
    """Простой тест с использованием assert"""
    print("=== Простой тест ===")
    
    # Подготовка данных
    books = []
    new_book = {"id": "1", "title": "Тест", "author": "Автор", "year": "2024", "status": "available"}
    
    # Выполнение операции
    books.append(new_book)
    
    # Проверка результата
    assert len(books) == 1, "Книга не добавлена"
    assert books[0]['title'] == "Тест", "Неверное название книги"
    
    print("✓ Тест пройден")


# ============================================================
# ПОДХОД 2: Использование unittest (стандартная библиотека)
# ============================================================

import unittest
import json
import os

class TestLibrarySystem(unittest.TestCase):
    """Класс для тестирования библиотечной системы"""
    
    def setUp(self):
        """Выполняется перед каждым тестом"""
        self.test_file = "test_library.json"
        self.books = [
            {"id": "1", "title": "Книга 1", "author": "Автор 1", "year": "2020", "status": "available"},
            {"id": "2", "title": "Книга 2", "author": "Автор 2", "year": "2021", "status": "issued"}
        ]
    
    def tearDown(self):
        """Выполняется после каждого теста"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    
    def test_add_book(self):
        """Тест добавления книги"""
        initial_count = len(self.books)
        new_book = {"id": "3", "title": "Новая книга", "author": "Новый автор", "year": "2022", "status": "available"}
        
        self.books.append(new_book)
        
        self.assertEqual(len(self.books), initial_count + 1)
        self.assertIn(new_book, self.books)
    
    def test_find_book_by_id(self):
        """Тест поиска книги по ID"""
        # Поиск существующей книги
        found = None
        for book in self.books:
            if book['id'] == "1":
                found = book
                break
        
        self.assertIsNotNone(found)
        self.assertEqual(found['title'], "Книга 1")
        
        # Поиск несуществующей книги
        not_found = None
        for book in self.books:
            if book['id'] == "999":
                not_found = book
                break
        
        self.assertIsNone(not_found)
    
    def test_unique_id(self):
        """Тест уникальности ID"""
        ids = [book['id'] for book in self.books]
        unique_ids = set(ids)
        
        self.assertEqual(len(ids), len(unique_ids), "Найдены дублирующиеся ID")
    
    def test_update_status(self):
        """Тест обновления статуса"""
        book = self.books[0]
        original_status = book['status']
        new_status = "issued" if original_status == "available" else "available"
        
        book['status'] = new_status
        
        self.assertEqual(book['status'], new_status)
        self.assertNotEqual(book['status'], original_status)
    
    def test_delete_book(self):
        """Тест удаления книги"""
        initial_count = len(self.books)
        book_to_delete = self.books[0]
        
        self.books.remove(book_to_delete)
        
        self.assertEqual(len(self.books), initial_count - 1)
        self.assertNotIn(book_to_delete, self.books)
    
    def test_statistics(self):
        """Тест статистики"""
        total = len(self.books)
        issued = sum(1 for book in self.books if book['status'] == "issued")
        available = sum(1 for book in self.books if book['status'] == "available")
        
        self.assertEqual(total, issued + available)
        self.assertGreaterEqual(total, 0)


# ============================================================
# ПОДХОД 3: Тестирование с использованием pytest (популярная библиотека)
# ============================================================

"""
Для использования pytest установите: pip install pytest

Затем запустите: pytest test_examples.py
"""

def test_book_creation():
    """Pytest тест: создание книги"""
    book = {
        "id": "1",
        "title": "Тестовая книга",
        "author": "Тестовый автор",
        "year": "2024",
        "status": "available"
    }
    
    assert book['id'] == "1"
    assert book['title'] == "Тестовая книга"
    assert book['status'] in ["available", "issued"]


def test_search_by_author():
    """Pytest тест: поиск по автору"""
    books = [
        {"id": "1", "author": "Лев Толстой"},
        {"id": "2", "author": "Федор Достоевский"},
        {"id": "3", "author": "Лев Толстой"}
    ]
    
    # Регистронезависимый поиск
    search_term = "толстой"
    results = [b for b in books if search_term.lower() in b['author'].lower()]
    
    assert len(results) == 2
    assert all(search_term.lower() in b['author'].lower() for b in results)


# ============================================================
# ПОДХОД 4: Тестирование с mock-объектами
# ============================================================

from unittest.mock import patch, mock_open

def test_load_data_with_mock():
    """Тест загрузки данных с использованием mock"""
    
    # Симулируем содержимое файла
    mock_json_data = '[{"id": "1", "title": "Mock Book"}]'
    
    with patch('builtins.open', mock_open(read_data=mock_json_data)):
        with patch('os.path.exists', return_value=True):
            # Здесь можно вызвать функцию load_data()
            # и проверить, что она правильно обрабатывает данные
            pass


# ============================================================
# ПОДХОД 5: Параметризованные тесты
# ============================================================

def test_status_validation():
    """Тест валидации статуса с разными значениями"""
    valid_statuses = ["available", "issued"]
    invalid_statuses = ["AVAILABLE", "Available", "выдана", "в наличии", ""]
    
    # Проверяем валидные статусы
    for status in valid_statuses:
        assert status in ["available", "issued"], f"Статус {status} должен быть валидным"
    
    # Проверяем невалидные статусы
    for status in invalid_statuses:
        assert status not in ["available", "issued"], f"Статус {status} должен быть невалидным"


# ============================================================
# ПОДХОД 6: Тестирование граничных случаев (Edge Cases)
# ============================================================

def test_edge_cases():
    """Тесты граничных случаев"""
    print("\n=== Тесты граничных случаев ===")
    
    # Пустой список книг
    books = []
    assert len(books) == 0, "Пустой список должен иметь длину 0"
    print("✓ Пустой список обработан корректно")
    
    # Книга с пустыми полями
    empty_book = {"id": "", "title": "", "author": "", "year": "", "status": ""}
    books.append(empty_book)
    assert len(books) == 1, "Книга с пустыми полями должна добавляться"
    print("✓ Книга с пустыми полями добавлена")
    
    # Очень длинный ID
    long_id = "1" * 1000
    long_id_book = {"id": long_id, "title": "Test", "author": "Test", "year": "2024", "status": "available"}
    assert len(long_id_book['id']) == 1000, "Длинный ID должен сохраняться"
    print("✓ Длинный ID обработан корректно")
    
    # Специальные символы в названии
    special_book = {"id": "1", "title": "Книга!@#$%^&*()", "author": "Автор", "year": "2024", "status": "available"}
    assert "!@#$%^&*()" in special_book['title'], "Специальные символы должны сохраняться"
    print("✓ Специальные символы обработаны корректно")


# ============================================================
# ПОДХОД 7: Тестирование производительности
# ============================================================

import time

def test_performance():
    """Тест производительности операций"""
    print("\n=== Тест производительности ===")
    
    # Создаем большой список книг
    books = [
        {"id": str(i), "title": f"Книга {i}", "author": f"Автор {i}", "year": "2024", "status": "available"}
        for i in range(10000)
    ]
    
    # Тестируем поиск по ID
    start_time = time.time()
    for book in books:
        if book['id'] == "5000":
            break
    search_time = time.time() - start_time
    
    assert search_time < 1, f"Поиск занял слишком много времени: {search_time:.4f} сек"
    print(f"✓ Поиск среди 10000 книг: {search_time:.4f} сек")


# ============================================================
# ПОДХОД 8: Интеграционные тесты
# ============================================================

def test_full_workflow():
    """Интеграционный тест полного рабочего процесса"""
    print("\n=== Интеграционный тест ===")
    
    # Шаг 1: Создаем новую библиотеку
    books = []
    print("  1. Создана пустая библиотека")
    
    # Шаг 2: Добавляем книги
    books.append({"id": "1", "title": "Книга 1", "author": "Автор 1", "year": "2020", "status": "available"})
    books.append({"id": "2", "title": "Книга 2", "author": "Автор 2", "year": "2021", "status": "available"})
    print("  2. Добавлено 2 книги")
    
    # Шаг 3: Ищем книгу
    found = next((b for b in books if b['id'] == "1"), None)
    assert found is not None, "Книга должна быть найдена"
    print("  3. Книга найдена по ID")
    
    # Шаг 4: Обновляем статус
    found['status'] = "issued"
    assert found['status'] == "issued", "Статус должен быть обновлен"
    print("  4. Статус обновлен")
    
    # Шаг 5: Проверяем статистику
    total = len(books)
    issued = sum(1 for b in books if b['status'] == "issued")
    assert total == 2, "Всего должно быть 2 книги"
    assert issued == 1, "Должна быть 1 выданная книга"
    print("  5. Статистика корректна")
    
    # Шаг 6: Удаляем книгу
    books = [b for b in books if b['id'] != "1"]
    assert len(books) == 1, "Должна остаться 1 книга"
    print("  6. Книга удалена")
    
    print("✓ Полный рабочий процесс выполнен успешно")


# ============================================================
# ЗАПУСК ПРИМЕРОВ
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("ПРИМЕРЫ РАЗЛИЧНЫХ ПОДХОДОВ К ТЕСТИРОВАНИЮ")
    print("=" * 60)
    
    # Простые тесты
    simple_test_example()
    
    # Граничные случаи
    test_edge_cases()
    
    # Производительность
    test_performance()
    
    # Интеграционный тест
    test_full_workflow()
    
    # Запуск unittest тестов
    print("\n" + "=" * 60)
    print("ЗАПУСК UNITTEST ТЕСТОВ")
    print("=" * 60)
    suite = unittest.TestLoader().loadTestsFromTestCase(TestLibrarySystem)
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
    
    print("\n" + "=" * 60)
    print("ВСЕ ПРИМЕРЫ ВЫПОЛНЕНЫ!")
    print("=" * 60)
    print("\nПолезные команды:")
    print("  - Запуск unittest: python -m unittest test_examples.py")
    print("  - Запуск pytest: pytest test_examples.py -v")
    print("  - Запуск с покрытием: pytest test_examples.py --cov")

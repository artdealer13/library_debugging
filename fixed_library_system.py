import json 
import os 

DATA_FILE = "library.json" 

def load_data(): 
    """Загрузить данные из JSON файла.""" 
    # исправил - добавил двоеточие
    if not os.path.exists(DATA_FILE): 
        return [] 
    # добавил кодировку utf-8 для кириллицы
    with open(DATA_FILE, 'r', encoding='utf-8') as f: 
        data = json.load(f) 
    return data 

def save_data(books): 
    """Сохранить данные в JSON файл.""" 
    with open(DATA_FILE, 'w', encoding='utf-8') as f: 
        json.dump(books, f, indent=4, ensure_ascii=False) 

def add_book(books): 
    """Добавить новую книгу.""" 
    book_id = input("Введите ID книги: ") 
    
    for book in books: 
        if book['id'] == book_id: 
            print("Ошибка: Книга с таким ID уже существует!") 
            return 
    
    title = input("Введите название книги: ") 
    author = input("Введите автора книги: ") 
    year = input("Введите год издания: ") 
    status = input("Введите статус (available/issued): ") 
    
    new_book = { 
        "id": book_id, 
        "title": title, 
        "author": author, 
        "year": year, 
        "status": status
    } 
    
    # исправил - убрал books = 
    books.append(new_book) 
    save_data(books) 
    print("Книга успешно добавлена!") 

def find_book_by_id(books): 
    """Найти книгу по ID.""" 
    book_id = input("Введите ID для поиска: ") 
    
    for i in range(len(books)): 
        # тут было = вместо ==
        if books[i]['id'] == book_id: 
            print(f"Найдена: {books[i]}") 
            return 
    print("Книга не найдена.") 

def find_books_by_author(books): 
    """Найти книги по автору.""" 
    author_name = input("Введите имя автора: ").lower() 
    found_books = [] 
    
    # было book_list, исправил на books
    for book in books: 
        if author_name in book['author'].lower(): 
            found_books.append(book) 
    
    if found_books: 
        print(f"Найдено {len(found_books)} книг:") 
        for b in found_books: 
            print(f" - {b['title']} ({b['year']})") 
    else: 
        print("Книги данного автора не найдены.") 

def update_book_status(books): 
    """Обновить статус книги.""" 
    book_id = input("Введите ID книги для обновления: ") 
    
    for book in books: 
        if book['id'] == book_id: 
            new_status = input("Введите новый статус (available/issued): ") 
            
            book['status'] = new_status 
            save_data(books) 
            print("Статус обновлен!") 
            return 
    print("Книга не найдена.") 

def delete_book(books): 
    """Удалить книгу по ID.""" 
    book_id = input("Введите ID книги для удаления: ") 
    
    # использую enumerate чтоб правильно удалить
    for i, book in enumerate(books): 
        if book['id'] == book_id: 
            del books[i] 
            # сначала сохраняю потом пишу
            save_data(books) 
            print("Книга удалена!") 
            return 
    print("Книга не найдена.") 

def print_statistics(books): 
    """Вывести статистику.""" 
    total = len(books) 
    
    issued_count = len([book for book in books if book['status'] == "issued"]) 
    
    print(f"Всего книг: {total}") 
    print(f"Книг выдано: {issued_count}") 

def main(): 
    books = load_data() 
    
    while True: 
        print("\n--- Библиотечная система ---") 
        print("1. Добавить книгу") 
        print("2. Найти книгу по ID") 
        print("3. Найти книги по автору") 
        print("4. Обновить статус книги") 
        print("5. Удалить книгу") 
        print("6. Статистика") 
        print("0. Выход") 
        
        choice = input("Выберите действие: ") 
        
        if choice == "1": 
            add_book(books) 
        elif choice == "2": 
            find_book_by_id(books) 
        elif choice == "3": 
            find_books_by_author(books) 
        elif choice == "4": 
            update_book_status(books) 
        elif choice == "5": 
            delete_book(books) 
        elif choice == "6": 
            print_statistics(books) 
        elif choice == "0": 
            print("Выход из программы.") 
            break 
        else: 
            print("Неверный ввод. Попробуйте снова.") 

if __name__ == "__main__": 
    main() 

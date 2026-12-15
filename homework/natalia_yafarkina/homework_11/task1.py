class Book:
    page_material = 'бумага'
    is_presence_text = True

    def __init__(self, book_title, author, number_pages, isbn, is_reserved):
        self.book_title = book_title
        self.author = author
        self.number_pages = number_pages
        self.isbn = isbn
        self.is_reserved = is_reserved

    def info_is_reserved(self):
        if self.is_reserved:
            print(f'Название: {self.book_title}, Автор: {self.author}, страниц: {self.number_pages}, зарезервирована')
        else:
            print(f'Название: {self.book_title}, Автор: {self.author}, страниц: {self.number_pages}')


class StudyBook(Book):
    is_tasks = True

    def __init__(self, book_title, author, number_pages, isbn, is_reserved, subject, degree_class):
        super().__init__(book_title, author, number_pages, isbn, is_reserved)
        self.subject = subject
        self.degree_class = degree_class

    def info_is_reserved(self):
        if self.is_reserved:
            print(f'Название: {self.book_title}, Автор: {self.author}, страниц: {self.number_pages},'
                  f' предмет: {self.subject}, класс: {self.degree_class}, зарезервирована')
        else:
            print(f'Название: {self.book_title}, Автор: {self.author}, страниц: {self.number_pages},'
                  f' предмет: {self.subject}, класс: {self.degree_class}')


def print_books(books_list):
    for book in books_list:
        book.info_is_reserved()


books = [
    Book('Мастер и Маргарита', 'Михаил Булгаков', 480, '978-5-699-12014-7', False),
    Book('Преступление и наказание', 'Федор Достоевский', 608, '978-5-389-04917-8', False),
    Book('Три товарища', 'Эрих Мария Ремарк', 480, '978-5-17-062836-0', False),
    Book('Маленький принц', 'Антуан де Сент-Экзюпери', 112, '978-5-699-92305-2', False),
    Book('Отцы и дети', 'Иван Тургенев', 288, '978-5-389-04479-1', False),
]
books[0].is_reserved = True
books[2].is_reserved = True

study_books = [
    StudyBook('геометрия', 'Михаил Иванов', 250, '978-5-699-12014-1', False, 'геометрия', 7),
    StudyBook('физика', 'Александр Перышкин', 250, '978-5-699-12014-2', False, 'физика', 7),
    StudyBook('алгебра', 'Михаил Иванов', 250, '978-5-699-12014-3', False, 'алгебра', 7),
]
study_books[0].is_reserved = True
study_books[2].is_reserved = True

print_books(books)
print_books(study_books)

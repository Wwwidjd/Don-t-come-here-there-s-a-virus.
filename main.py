import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

class MovieLibrary:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library - Личная кинотека")
        self.root.geometry("900x600")
        
        # Файл для хранения данных
        self.data_file = "movies.json"
        
        # Загружаем данные
        self.movies = self.load_movies()
        
        # Создаем интерфейс
        self.create_widgets()
        
        # Обновляем таблицу
        self.refresh_table()
    
    def load_movies(self):
        """Загружает фильмы из JSON файла"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as file:
                    return json.load(file)
            except:
                return []
        return []
    
    def save_movies(self):
        """Сохраняет фильмы в JSON файл"""
        with open(self.data_file, 'w', encoding='utf-8') as file:
            json.dump(self.movies, file, ensure_ascii=False, indent=2)
    
    def create_widgets(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Заголовок
        title_label = ttk.Label(main_frame, text="Movie Library", font=("Arial", 20, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Рамка для ввода данных
        input_frame = ttk.LabelFrame(main_frame, text="Добавление нового фильма", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Поля ввода
        # Название
        ttk.Label(input_frame, text="Название:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.title_entry = ttk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, pady=5, padx=5)
        
        # Жанр
        ttk.Label(input_frame, text="Жанр:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.genre_entry = ttk.Entry(input_frame, width=30)
        self.genre_entry.grid(row=1, column=1, pady=5, padx=5)
        
        # Год
        ttk.Label(input_frame, text="Год выпуска:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.year_entry = ttk.Entry(input_frame, width=30)
        self.year_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Рейтинг
        ttk.Label(input_frame, text="Рейтинг (0-10):").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.rating_entry = ttk.Entry(input_frame, width=30)
        self.rating_entry.grid(row=3, column=1, pady=5, padx=5)
        
        # Кнопка добавления
        add_button = ttk.Button(input_frame, text="Добавить фильм", command=self.add_movie)
        add_button.grid(row=4, column=0, columnspan=2, pady=10)
        
        # Рамка для фильтрации
        filter_frame = ttk.LabelFrame(main_frame, text="Фильтрация", padding="10")
        filter_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Фильтр по жанру
        ttk.Label(filter_frame, text="Фильтр по жанру:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.genre_filter = ttk.Entry(filter_frame, width=20)
        self.genre_filter.grid(row=0, column=1, pady=5, padx=5)
        
        # Фильтр по году
        ttk.Label(filter_frame, text="Фильтр по году:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.year_filter = ttk.Entry(filter_frame, width=20)
        self.year_filter.grid(row=1, column=1, pady=5, padx=5)
        
        # Кнопки фильтрации
        filter_button = ttk.Button(filter_frame, text="Применить фильтры", command=self.apply_filters)
        filter_button.grid(row=2, column=0, pady=5)
        
        reset_button = ttk.Button(filter_frame, text="Сбросить фильтры", command=self.reset_filters)
        reset_button.grid(row=2, column=1, pady=5)
        
        # Таблица для отображения фильмов
        table_frame = ttk.Frame(main_frame)
        table_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Создаем таблицу
        columns = ("Название", "Жанр", "Год", "Рейтинг")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Настройка колонок
        self.tree.heading("Название", text="Название")
        self.tree.heading("Жанр", text="Жанр")
        self.tree.heading("Год", text="Год")
        self.tree.heading("Рейтинг", text="Рейтинг")
        
        self.tree.column("Название", width=250)
        self.tree.column("Жанр", width=150)
        self.tree.column("Год", width=100)
        self.tree.column("Рейтинг", width=100)
        
        # Добавляем скроллбар
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Кнопка удаления фильма
        delete_button = ttk.Button(main_frame, text="Удалить выбранный фильм", command=self.delete_movie)
        delete_button.grid(row=4, column=0, columnspan=2, pady=5)
        
        # Информационная метка
        self.info_label = ttk.Label(main_frame, text=f"Всего фильмов в библиотеке: {len(self.movies)}")
        self.info_label.grid(row=5, column=0, columnspan=2, pady=5)
        
        # Настройка веса колонок
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
    
    def validate_input(self, title, genre, year, rating):
        """Проверяет корректность ввода"""
        if not title or not genre:
            messagebox.showerror("Ошибка", "Название и жанр не могут быть пустыми!")
            return False
        
        try:
            year_int = int(year)
            current_year = datetime.now().year
            if year_int < 1888 or year_int > current_year:
                messagebox.showerror("Ошибка", f"Год должен быть между 1888 и {current_year}!")
                return False
        except ValueError:
            messagebox.showerror("Ошибка", "Год должен быть числом!")
            return False
        
        try:
            rating_float = float(rating)
            if rating_float < 0 or rating_float > 10:
                messagebox.showerror("Ошибка", "Рейтинг должен быть от 0 до 10!")
                return False
        except ValueError:
            messagebox.showerror("Ошибка", "Рейтинг должен быть числом!")
            return False
        
        return True
    
    def add_movie(self):
        """Добавляет новый фильм"""
        title = self.title_entry.get().strip()
        genre = self.genre_entry.get().strip()
        year = self.year_entry.get().strip()
        rating = self.rating_entry.get().strip()
        
        if self.validate_input(title, genre, year, rating):
            movie = {
                "title": title,
                "genre": genre,
                "year": int(year),
                "rating": float(rating)
            }
            
            self.movies.append(movie)
            self.save_movies()
            
            # Очищаем поля
            self.title_entry.delete(0, tk.END)
            self.genre_entry.delete(0, tk.END)
            self.year_entry.delete(0, tk.END)
            self.rating_entry.delete(0, tk.END)
            
            # Обновляем таблицу
            self.refresh_table()
            
            messagebox.showinfo("Успех", f"Фильм '{title}' успешно добавлен!")
    
    def refresh_table(self, filtered_movies=None):
        """Обновляет таблицу с фильмами"""
        # Очищаем таблицу
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Используем отфильтрованные фильмы или все
        movies_to_show = filtered_movies if filtered_movies is not None else self.movies
        
        # Добавляем фильмы в таблицу
        for movie in movies_to_show:
            self.tree.insert("", tk.END, values=(
                movie["title"],
                movie["genre"],
                movie["year"],
                f"{movie['rating']:.1f}"
            ))
        
        # Обновляем информационную метку
        self.info_label.config(text=f"Всего фильмов в библиотеке: {len(self.movies)} | Отображено: {len(movies_to_show)}")
    
    def apply_filters(self):
        """Применяет фильтры к списку фильмов"""
        genre_filter = self.genre_filter.get().strip().lower()
        year_filter = self.year_filter.get().strip()
        
        filtered_movies = self.movies.copy()
        
        # Фильтр по жанру
        if genre_filter:
            filtered_movies = [m for m in filtered_movies if genre_filter in m["genre"].lower()]
        
        # Фильтр по году
        if year_filter:
            try:
                year_int = int(year_filter)
                filtered_movies = [m for m in filtered_movies if m["year"] == year_int]
            except ValueError:
                messagebox.showerror("Ошибка", "Год для фильтрации должен быть числом!")
                return
        
        self.refresh_table(filtered_movies)
    
    def reset_filters(self):
        """Сбрасывает все фильтры"""
        self.genre_filter.delete(0, tk.END)
        self.year_filter.delete(0, tk.END)
        self.refresh_table()
    
    def delete_movie(self):
        """Удаляет выбранный фильм"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Предупреждение", "Выберите фильм для удаления!")
            return
        
        # Получаем название фильма
        values = self.tree.item(selected_item[0])['values']
        movie_title = values[0]
        
        # Подтверждение удаления
        if messagebox.askyesno("Подтверждение", f"Вы уверены, что хотите удалить фильм '{movie_title}'?"):
            # Находим и удаляем фильм из списка
            for i, movie in enumerate(self.movies):
                if movie["title"] == movie_title and movie["year"] == int(values[2]):
                    del self.movies[i]
                    break
            
            self.save_movies()
            self.refresh_table()
            messagebox.showinfo("Успех", f"Фильм '{movie_title}' успешно удален!")

def main():
    root = tk.Tk()
    app = MovieLibrary(root)
    root.mainloop()

if __name__ == "__main__":
    main()
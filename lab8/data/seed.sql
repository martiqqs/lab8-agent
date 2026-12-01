-- Дані з Лабораторної роботи №4 (адаптовано під SQLite)
CREATE TABLE departments (
    department_id   INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL
);

CREATE TABLE teachers (
    teacher_id    INTEGER PRIMARY KEY,
    full_name     TEXT NOT NULL,
    address       TEXT,
    position      TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    phone         TEXT NOT NULL,
    department_id INTEGER NOT NULL REFERENCES departments (department_id)
);

CREATE TABLE disciplines (
    discipline_id   INTEGER PRIMARY KEY,
    discipline_name TEXT NOT NULL,
    hours_count     INTEGER NOT NULL,
    control_type    TEXT NOT NULL
);

CREATE TABLE teaching_assignments (
    assignment_id    INTEGER PRIMARY KEY,
    teacher_id       INTEGER NOT NULL REFERENCES teachers (teacher_id),
    discipline_id    INTEGER NOT NULL REFERENCES disciplines (discipline_id),
    classroom_number TEXT NOT NULL,
    UNIQUE (teacher_id, discipline_id)
);

INSERT INTO departments (department_id, department_name) VALUES
    (1, 'Безпека інформаційних технологій'),
    (2, 'Захист інформації'),
    (3, 'Кібербезпека'),
    (4, 'Інформаційні системи та мережі');

INSERT INTO teachers (teacher_id, full_name, address, position, email, phone, department_id) VALUES
    (1, 'Максимович Максим Віталійович', 'м. Львів, вул. Степана Бандери, 12', 'Асистент', 'maksym.maksymovych@lpnu.ua', '+380501234501', 1),
    (2, 'Вашкурак Юрій Зіновійович', 'м. Львів, вул. Наукова, 45', 'Доцент', 'yurii.vashkurak@lpnu.ua', '+380671234502', 1),
    (3, 'Назаркевич Ігор Богданович', 'м. Львів, вул. Стрийська, 88', 'Асистент', 'ihor.nazarkevych@lpnu.ua', '+380931234503', 2),
    (4, 'Банах Роман Ігорович', 'м. Львів, вул. Личаківська, 15', 'Доцент', 'roman.banakh@lpnu.ua', '+380501234504', 2),
    (5, 'Журавель Ігор Михайлович', 'м. Львів, вул. Городоцька, 102', 'Старший викладач', 'ihor.zhuravel@lpnu.ua', '+380671234505', 1),
    (6, 'Коробейнікова Тетяна Іванівна', 'м. Львів, вул. Володимира Великого, 7', 'Професор', 'tetiana.korobeinikova@lpnu.ua', '+380931234506', 3),
    (7, 'Кухарська Наталія Павлівна', 'м. Львів, вул. Антоновича, 33', 'Асистент', 'nataliia.kukharska@lpnu.ua', '+380501234507', 3),
    (8, 'Кузик Олександр Олександрович', 'м. Львів, вул. Шевченка, 56', 'Доцент', 'oleksandr.kuzyk@lpnu.ua', '+380671234508', 4),
    (9, 'Мичуда Леся Зиновіївна', 'м. Львів, вул. Сихівська, 21', 'Професор', 'lesia.mychuda@lpnu.ua', '+380931234509', 2),
    (10, 'Гнатюк Оксана Василівна', 'м. Львів, вул. Зелена, 90', 'Асистент', 'oksana.hnatiuk@lpnu.ua', '+380501234510', 4),
    (11, 'Міллер Оксана Михайлівна', 'м. Львів, вул. Пекарська, 18', 'Професор', 'oksana.miller@lpnu.ua', '+380671234511', 1),
    (12, 'Русинко Моріка Костянтинівна', 'м. Львів, вул. Кульпарківська, 44', 'Доцент', 'morika.rusynko@lpnu.ua', '+380931234512', 3),
    (13, 'Сколоздра Мирослава Михайлівна', 'м. Львів, вул. Луганська, 5', 'Доцент', 'myroslava.skolozdra@lpnu.ua', '+380501234513', 4),
    (14, 'Цебак Олег Анатолійович', 'м. Львів, вул. Єфремова, 27', 'Асистент', 'oleh.tsebak@lpnu.ua', '+380671234514', 2),
    (15, 'Гасілін Дмитро Леонідович', 'м. Львів, вул. Угорська, 63', 'Доцент', 'dmytro.hasilin@lpnu.ua', '+380931234515', 1);

INSERT INTO disciplines (discipline_id, discipline_name, hours_count, control_type) VALUES
    (1, 'Технології вебпрограмування', 120, 'Іспит'),
    (2, 'Теорія інформації та кодування', 90, 'Іспит'),
    (3, 'Програмування скриптовими мовами', 150, 'Іспит'),
    (4, 'Бази даних', 120, 'Іспит'),
    (5, 'Криптографія', 105, 'Іспит'),
    (6, 'Комп''ютерні мережі', 120, 'Іспит'),
    (7, 'Операційні системи', 90, 'Залік'),
    (8, 'Кібербезпека', 135, 'Іспит'),
    (9, 'Алгоритми та структури даних', 120, 'Іспит'),
    (10, 'Захист інформації в мережах', 90, 'Залік'),
    (11, 'Основи програмування', 150, 'Іспит'),
    (12, 'Інформаційна безпека', 60, 'Залік');

INSERT INTO teaching_assignments (assignment_id, teacher_id, discipline_id, classroom_number) VALUES
    (1, 1, 1, '101'), (2, 2, 2, '305'), (3, 3, 3, '412'), (4, 1, 3, '412а'),
    (5, 2, 1, '101'), (6, 4, 2, '210'), (7, 4, 5, '211'), (8, 5, 4, '305'),
    (9, 5, 3, '412'), (10, 6, 8, '501'), (11, 6, 12, '502'), (12, 7, 11, '110'),
    (13, 7, 9, '111'), (14, 8, 6, '320'), (15, 8, 10, '321'), (16, 9, 5, '211'),
    (17, 9, 7, '215'), (18, 10, 11, '110а'), (19, 11, 12, '502'), (20, 11, 8, '501'),
    (21, 12, 9, '111'), (22, 13, 4, '305а'), (23, 13, 6, '320'), (24, 14, 7, '215'),
    (25, 15, 1, '101а');

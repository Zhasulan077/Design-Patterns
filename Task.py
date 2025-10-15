from dataclasses import dataclass

@dataclass(frozen=True)
class Grade:
    student: str
    subject: str
    score: float

    def with_score(self, new_score: float) -> "Grade":
        # Жаңа мәнмен жаңа объект қайтарады
        return Grade(self.student, self.subject, new_score)

@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def move(self, dx: int, dy: int) -> "Point":
        # Ескі объект өзгермейді, жаңа объект жасалады
        return Point(self.x + dx, self.y + dy)

# Қолдану мысалы
if __name__ == "__main__":
    g1 = Grade("Edige", "Math", 85.0)
    print("Бастапқы бағасы:", g1)

    g2 = g1.with_score(90.0)
    print("Жаңа объект (өзгертілген емес, қайта жасалған):", g2)

    print("Бастапқы объект сол күйінде қалды:", g1) 

    p1 = Point(2, 3)
    p2 = p1.move(1, -2)

    print("Нүкте 1:", p1)
    print("Нүкте 2 (жылжыған):", p2)

    print("Нүкте 3:", p1)
    print("Нүкте 4 (жылжыған):", p2)



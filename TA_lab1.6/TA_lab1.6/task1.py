def find_unique_words(sentence):
    """
    Знаходить усі унікальні слова в реченні з повною обробкою даних.
    Використовує різні конструкції Python:
    - Розгалуження (if-else) для перевірки типу вхідних даних та фільтрації порожніх слів.
    - Comprehensions для очищення слів від пунктуації та приведення до нижнього регістру.
    - Цикл для відбору лише непорожніх слів.
    - Пошук унікальних слів через множину (set).
    - Обробка помилок через try-except для забезпечення стабільності функції.
    :param sentence: Вхідний рядок, з якого потрібно знайти унікальні слова.
    :return: Список унікальних слів або повідомлення про помилку.
    """
    try:
        if not isinstance(sentence, str):
            raise ValueError("Вхідні дані мають бути рядком!")

        raw_words = sentence.lower().split()
        clean_words = [word.strip(".,!?;:-") for word in raw_words]

        filtered_words = []
        for word in clean_words:
            if word:
                filtered_words.append(word)

        unique_words = list(set(filtered_words))
        
        return unique_words

    except Exception as e:
        return f"Виникла помилка: {e}"

text = "Сонце світить, сонце гріє! Ясне сонце..."
result = find_unique_words(text)

print("Результат:", result)

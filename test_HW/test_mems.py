import pytest
from mems import MemeCollection


#Фикстура создающая пустую коллекцию

@pytest.fixture
def collection_is_empty():
    return MemeCollection()

#Фикстура добавляющая мемы

@pytest.fixture
def not_empty_collection_mems():
    collection = MemeCollection()
    collection.add_meme("Да это жестко", "пьяные", "143")
    collection.add_meme("Штаны за 40 грывень", "одежда", "200")
    collection.add_meme("Сколько будет 150+150", "приколы из школы", "301")
    return collection


#Фикстура очищающая коллекцию

@pytest.fixture
def collection_is_clean(not_empty_collection_mems: MemeCollection):
    yield not_empty_collection_mems
    not_empty_collection_mems.clear()

#Новая коллекция мемов пустая

def test_empty_collection(collection_is_empty: MemeCollection):
    collection = collection_is_empty
    assert len(collection.memes) == 0, "Collection is not empty"

#Подготовленная через фикстуру коллекция содержит мемы

def test_not_empty_collection_mems(not_empty_collection_mems: MemeCollection):
    collection = not_empty_collection_mems
    assert len(collection.memes) != 0, "Empty collection"

#Hовый мем успешно добавляется в коллекцию

def test_add_mem(collection_is_empty: MemeCollection):
    collection_is_empty.add_meme("Кит ты маму мав","dd", "13123")
    assert len(collection_is_empty.memes) == 1, "Mem not add"

#после добавления количество мемов увеличивается на 1;

def test_mem_quantity_rise(collection_is_empty: MemeCollection):
    collection = collection_is_empty
    collection.add_meme("Кит ты маму мав?", "коты", "7041")
    assert len(collection.memes) == 1, "Adding is broken"

#данные добавленного мема сохраняются корректно: title, category, likes

def test_mem_correct_input(collection_is_empty: MemeCollection):
    collection = collection_is_empty
    collection.add_meme("Кит ты маму мав?", "коты", "7041")
    assert collection.memes[0]['title'] == "Кит ты маму мав?"
    assert collection.memes[0]['category'] == "коты"
    assert collection.memes[0]['likes'] == "7041"


# 3. Проверьте поиск по категории
# Напишите тесты для метода get_by_category.
# Нужно проверить два сценария:

# Категория существует — метод возвращает список мемов этой категории.
def test_category(not_empty_collection_mems: MemeCollection):
    collection = not_empty_collection_mems
    res = collection.get_by_category("Одежда")
    assert len(res) > 0,"Категории не существует"

# Категория не существует — метод возвращает пустой список.
def test_category_negative(not_empty_collection_mems: MemeCollection):
    collection = not_empty_collection_mems
    res = collection.get_by_category("Баян")
    assert len(res) == 0,"Категории не существует"    

# Напишите тесты для метода get_most_popular.

# Нужно проверить три сценария:

# в коллекции нет мемов — метод возвращает None;
def test_empty_popular_metod(collection_is_empty: MemeCollection):
    collection = collection_is_empty
    res =collection.get_most_popular()
    assert res == None, "Мэмы все-таки есть"

# в коллекции несколько мемов с разным количеством лайков — метод возвращает мем с максимальным количеством лайков;

def test_get_most_popular_metod(collection_is_empty: MemeCollection):
    collection = collection_is_empty
    collection.add_meme(title = "Mem1", category = "Cat1", likes = "1")
    collection.add_meme(title = "Mem2", category = "Cat2", likes = "2")
    collection.add_meme(title = "Mem3", category = "Cat3", likes = "3")
    res = collection.get_most_popular()
    assert res["likes"] == "3", "Метод вернул мэм не с максимальным количеством лайков"

# в коллекции несколько мемов с одинаковым количеством лайков — метод возвращает один из мемов с этим значением.

def test_get_most_popular_metod_with_the_same_likes(collection_is_empty: MemeCollection):
    collection = collection_is_empty
    collection.add_meme(title = "Mem1", category = "Cat1", likes = "1")
    collection.add_meme(title = "Mem2", category = "Cat2", likes = "3")
    collection.add_meme(title = "Mem3", category = "Cat3", likes = "3")
    res = collection.get_most_popular()
    assert res["title"] == "Mem2" or res["title"] == "Mem3", "Ошбика"
   
# 5. Проверьте очистку коллекции
# Напишите тест, который:
# берёт заполненную коллекцию;
# вызывает метод clear;
# проверяет, что после очистки список мемов пустой.  

def test_clear_metod(not_empty_collection_mems: MemeCollection):
    collection = not_empty_collection_mems
    collection.clear()
    assert len(collection.memes) == 0, "List is not empty"

# 6. Проверьте валидацию входных данных
# Метод add_meme должен принимать только корректные данные.

# Требования к данным:

# title должен быть строкой;
# category должен быть строкой;
# likes должен быть числом;
# title не должен быть пустым;
# category не должен быть пустым;
# likes не должен быть отрицательным;
# Для проверки этих сценариев используйте pytest.mark.parametrize.

@pytest.mark.parametrize("title, category, likes, expected_res",[
    (111, "пьяные", "143", "title должен быть строкой"),
    ("Да это жестко", 123, "143", "category должен быть строкой"),
    ("Да это жестко", "пьяные", "chislo", "likes должен быть числом"),
    ("", "пьяные", "143", "title не должен быть пустым"),
    ("Да это жестко", "", "143", "category не должен быть пустым"),
    ("Да это жестко", "пьяные", "-300", "likes не должен быть отрицательным")
])
def test_validate_data(title, category, likes, expected_res):
    collection = MemeCollection()
    res = collection.add_meme(title, category, likes)
    assert res == expected_res, f"{expected_res}"
    
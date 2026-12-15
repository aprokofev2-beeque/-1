from task_2 import (
    build_chain,
    generate_text,
    get_start_states,
    load_text,
    split_words,
)


def test_load_and_split(tmp_path):
    file_path = tmp_path / "test.txt"
    file_path.write_text("Привет мир.\n  Новый   день!", encoding="utf-8")

    text = load_text(file_path)
    words = split_words(text)

    assert words == ["Привет", "мир.", "Новый", "день!"]


def test_build_chain_pairs():
    words = ["а", "б", "в", "а", "г"]
    chain = build_chain(words, order=1)

    assert chain == {
        ("а",): ["б", "г"],
        ("б",): ["в"],
        ("в",): ["а"],
    }


def test_build_chain_triples():
    words = ["один", "два", "три", "один", "два", "четыре"]
    chain = build_chain(words, order=2)

    assert chain == {
        ("один", "два"): ["три", "четыре"],
        ("два", "три"): ["один"],
        ("три", "один"): ["два"],
    }


def test_get_start_states():
    chain = {
        ("маленькое",): ["слово"],
        ("Большое",): ["слово"],
        ("Ещё",): ["одно"],
    }
    starts = get_start_states(chain)

    assert ("Большое",) in starts
    assert ("Ещё",) in starts
    assert ("маленькое",) not in starts


def test_generate_text():
    words = ["Утро", "бывает", "ранним.", "Утро", "радует", "солнцем."]
    chain = build_chain(words, order=1)

    text1 = generate_text(chain, 5, order=1, seed=10)
    text2 = generate_text(chain, 5, order=1, seed=10)

    assert text1 == text2
    assert len(text1.split()) == 5


def test_last_word_dead_end():
    words = ["Начало", "пути", "ведет", "в", "конец"]
    chain = build_chain(words, order=1)

    text = generate_text(chain, 8, order=1, seed=3)

    assert len(text.split()) == 8
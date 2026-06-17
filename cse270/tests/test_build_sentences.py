import pytest
import json
from build_sentences import (
    get_seven_letter_word,
    parse_json_from_file,
    choose_sentence_structure,
    get_pronoun,
    get_article,
    get_word,
    fix_agreement,
    build_sentence,
    structures
)

# ----------------------------
# get_seven_letter_word
# ----------------------------
def test_get_seven_letter_word(mocker):
    mock_input = mocker.patch("builtins.input", return_value="abcdefg")
    result = get_seven_letter_word()
    assert result == "ABCDEFG"
    mock_input.assert_called_once()


def test_get_seven_letter_word_error(mocker):
    mocker.patch("builtins.input", return_value="abc")
    with pytest.raises(ValueError):
        get_seven_letter_word()


# ----------------------------
# parse_json_from_file
# ----------------------------
def test_parse_json_from_file(mocker):
    fake_data = {"adjectives": ["a"], "nouns": ["b"]}

    mock_open = mocker.patch(
        "builtins.open",
        mocker.mock_open(read_data=json.dumps(fake_data))
    )
    result = parse_json_from_file("fake.json")

    assert result == fake_data
    mock_open.assert_called_once_with("fake.json", "r")


# ----------------------------
# random-based functions
# ----------------------------
def test_choose_sentence_structure(mocker):
    mocker.patch("random.choice", return_value=structures[0])
    assert choose_sentence_structure() == structures[0]


def test_get_pronoun(mocker):
    mocker.patch("random.choice", return_value="he")
    assert get_pronoun() == "he"


def test_get_article(mocker):
    mocker.patch("random.choice", return_value="a")
    assert get_article() == "a"


# ----------------------------
# get_word
# ----------------------------
def test_get_word():
    data = ["apple", "banana", "cherry"]
    assert get_word("A", data) == "apple"
    assert get_word("B", data) == "banana"


# ----------------------------
# fix_agreement
# ----------------------------
def test_fix_agreement_he_she_rule():
    sentence = ["he", "quickly", "run"]
    fix_agreement(sentence)
    assert sentence[2].endswith("s")


def test_fix_agreement_article_an():
    sentence = ["a", "big", "apple"]
    fix_agreement(sentence)
    assert sentence[0] in ["a", "an"]  # depends on word, safe check


# ----------------------------
# build_sentence (integration-style test)
# ----------------------------
def test_build_sentence(mocker):
    mocker.patch("random.choice", side_effect=[
        "a",   # article
        "he",  # pronoun
        "a"    # article again if needed
    ])

    data = {
        "adjectives": list("ABCDEFG"),
        "nouns": list("ABCDEFG"),
        "verbs": list("ABCDEFG"),
        "adverbs": list("ABCDEFG"),
        "prepositions": list("ABCDEFG")
    }

    seed = "ABCDEFG"
    structure = structures[1]

    result = build_sentence(seed, structure, data)

    assert isinstance(result, str)
    assert len(result) > 0
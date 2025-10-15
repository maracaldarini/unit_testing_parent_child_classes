from lib.track import *

def test_new_instance_with_title_and_artist_reflected_in_title_and_artist_self_properties():
    track = Track("title", "artist")
    assert track.title == "title"
    assert track.artist == "artist"

def test_calling_matches_on_matching_artist_value_returns_true():
    track = Track("Workhorse", "Feeling")
    assert track.matches("Feeling") == True

def test_calling_matches_on_matching_title_value_returns_true():
    track = Track("Workhorse", "Feeling")
    assert track.matches("Workhorse") == True

def test_calling_matches_with_no_matching_value_returns_false():
    track = Track("Workhorse", "Feeling")
    assert track.matches("Dog") == False

def test_calling_matches_with_matching_part_of_a_value_returns_true():
    track = Track("Workhorse", "Feeling")
    assert track.matches("horse") == True

def test_calling_matches_with_matching_value_different_letter_case_returns_true():
    track = Track("Workhorse", "Feeling")
    assert track.matches("FEELING") == True

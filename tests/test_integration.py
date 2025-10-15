from lib.music_library import *
from lib.track import *

def test_adding_two_tracks_is_reflected_in_tracks_self_property():
    library = MusicLibrary()
    track_1 = Track("Crown", "Billie Marten")
    track_2 = Track("Workhorse", "Friendship")
    library.add(track_1)
    library.add(track_2)
    assert library.tracks == [track_1, track_2]

def test_calling_search_with_keyword_matching_artist_in_added_tracks_returns_found_tracks():
    library = MusicLibrary()
    track_1 = Track("Crown", "Billie Marten")
    track_2 = Track("Workhorse", "Friendship")
    track_3 = Track("Feeling", "Billie Marten")
    library.add(track_1)
    library.add(track_2)
    library.add(track_3)
    assert library.search("Billie") == [track_1, track_3]

def test_calling_search_with_keyword_matching_title_in_added_tracks_returns_found_tracks():
    library = MusicLibrary()
    track_1 = Track("Crown", "Billie Marten")
    track_2 = Track("Workhorse", "Friendship")
    track_3 = Track("Feeling", "Billie Marten")
    library.add(track_1)
    library.add(track_2)
    library.add(track_3)
    assert library.search("Feeling") == [track_3]

def test_calling_search_with_keyword_matching_part_of_a_title_in_added_tracks_returns_found_track():
    library = MusicLibrary()
    track_1 = Track("Crown", "Billie Marten")
    track_2 = Track("Workhorse", "Friendship")
    track_3 = Track("Feeling", "Billie Marten")
    library.add(track_1)
    library.add(track_2)
    library.add(track_3)
    assert library.search("horse") == [track_2]

def test_calling_search_with_keyword_not_found_in_added_tracks_returns_empty_list():
    library = MusicLibrary()
    track_1 = Track("Crown", "Billie Marten")
    track_2 = Track("Workhorse", "Friendship")
    track_3 = Track("Feeling", "Billie Marten")
    library.add(track_1)
    library.add(track_2)
    library.add(track_3)
    assert library.search("Dog") == []


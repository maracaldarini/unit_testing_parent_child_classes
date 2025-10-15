from lib.music_library import *
from unittest.mock import Mock

def test_initially_tracks_self_property_is_empty_list():
    library = MusicLibrary()
    assert library.tracks == []

def test_adding_two_mock_tracks_is_reflected_in_tracks_self_property():
    library = MusicLibrary()
    fake_track_1 = Mock()
    fake_track_2 = Mock()
    library.add(fake_track_1)
    library.add(fake_track_2)
    assert library.tracks == [fake_track_1, fake_track_2]

def test_calling_search_with_keyword_matching_artist_value_in_mock_tracks_returns_found_tracks():
    library = MusicLibrary()
    fake_track_1 = Mock()
    fake_track_2 = Mock()
    fake_track_3 = Mock()
    fake_track_1.matches.return_value = True
    fake_track_2.matches.return_value = False
    fake_track_3.matches.return_value = False
    library.add(fake_track_1)
    library.add(fake_track_2)
    library.add(fake_track_3)
    assert library.search("Billie") == [fake_track_1]

def test_calling_search_with_keyword_not_found_in_added_tracks_returns_empty_list():
    library = MusicLibrary()
    fake_track_1 = Mock()
    fake_track_2 = Mock()
    fake_track_1.matches.return_value = False
    fake_track_2.matches.return_value = False
    library.add(fake_track_1)
    library.add(fake_track_2)
    assert library.search("Dog") == []
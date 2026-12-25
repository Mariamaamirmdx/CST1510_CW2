import sqlite3

from app_model.wishlist import Wishlist


def make(name="ali"):
    return Wishlist(sqlite3.connect(":memory:"), name)

def test_add_once():
    w = make()
    w.add("Japan")
    w.add("Japan")
    assert w.get_all() == [("Japan", 0)]

def test_visited():
    w = make()
    w.add("Japan")
    w.mark_visited("Japan")
    assert w.get_all() == [("Japan", 1)]

def test_remove():
    w = make()
    w.add("Japan")
    w.remove("Japan")
    assert w.get_all() == []
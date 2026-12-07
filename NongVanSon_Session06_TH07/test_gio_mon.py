import pytest
from NongVanSon_Session06_TH07.gio_mon import Basket


def test_pop_single_item():
    basket = Basket(["Phở bò"])
    assert basket.pop() == "Phở bò"
    assert len(basket) == 0
    assert basket.items() == []
    assert basket._data[0] is None


def test_pop_empty_basket_raises_index_error():
    basket = Basket([])
    with pytest.raises(IndexError):
        basket.pop()


def test_remove_adjacent_duplicates_removes_only_first():
    basket = Basket(["Trà đá", "Trà đá", "Bánh mì"])
    basket.remove("Trà đá")
    assert basket.items() == ["Trà đá", "Bánh mì"]
    assert len(basket) == 2


def test_remove_missing_item_raises_value_error():
    basket = Basket(["Phở bò", "Chè"])
    with pytest.raises(ValueError, match="không tìm thấy món"):
        basket.remove("Bún chả")
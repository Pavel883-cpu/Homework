"""Автотесты для транслятора конфигурационного языка (Вариант 30)."""

import pytest
from src.main import translate


def test_full_syntax() -> None:
    """Проверяет словари, комментарии, константы и префиксные операции."""
    src = """
    // Однострочный комментарий
    |# Многострочный #|
    A <- 10.0;
    B <- 3.0;
    table([
        Sum = ?(+ A 5.0),
        Diff = ?(- A B),
        Rem = ?(mod A B),
        MinVal = ?(min A B 1.5),
        Nested = table([
            Flag = .5
        ])
    ])
    """
    out = translate(src)
    assert "Sum: 15.0" in out
    assert "Diff: 7.0" in out
    assert "Rem: 1.0" in out
    assert "MinVal: 1.5" in out
    assert "Flag: 0.5" in out


def test_syntax_error() -> None:
    """Проверяет выявление синтаксической ошибки."""
    with pytest.raises(Exception):
        translate("table([ invalid = 123 ])")

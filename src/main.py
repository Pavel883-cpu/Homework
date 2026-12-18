"""Транслятор учебного конфигурационного языка в YAML (Вариант 30)."""

import argparse
import sys
from pathlib import Path
import yaml
from lark import Lark, Transformer, LarkError


class ConfigTransformer(Transformer):
    """Вычисляет константные выражения и строит словарь."""

    def __init__(self) -> None:
        super().__init__()
        self.consts: dict[str, object] = {}

    def number(self, items: list) -> float:
        """Преобразует токен числа в float."""
        return float(items[0])

    def var_ref(self, items: list) -> object:
        """Возвращает значение объявленной константы."""
        name = str(items[0])
        if name not in self.consts:
            raise ValueError(f"Неизвестная константа: {name}")
        return self.consts[name]

    def const_decl(self, items: list) -> None:
        """Сохраняет константу в таблицу символов."""
        self.consts[str(items[0])] = items[1]
        return None

    def pair(self, items: list) -> tuple[str, object]:
        """Формирует пару ключ-значение словаря."""
        return (str(items[0]), items[1])

    def dict_val(self, items: list) -> dict:
        """Собирает словарь из пар."""
        return dict(items)

    def op(self, items: list) -> str:
        """Возвращает имя операции или функции."""
        return str(items[0])

    def const_expr(self, items: list) -> float:
        """Вычисляет префиксное константное выражение."""
        operator, args = items[0], items[1:]
        if operator == "+":
            return sum(args)
        if operator == "-":
            return args[0] - args[1] if len(args) > 1 else -args[0]
        if operator == "mod":
            return args[0] % args[1]
        if operator == "min":
            return min(args)
        raise ValueError(f"Неизвестная операция: {operator}")

    def start(self, items: list) -> dict:
        """Объединяет корневые словари документа."""
        result = {}
        for item in items:
            if isinstance(item, dict):
                result.update(item)
        return result


def translate(text: str) -> str:
    """Переводит входной текст на учебном языке в YAML."""
    grammar_path = Path(__file__).parent / "grammar.lark"
    parser = Lark(grammar_path.read_text(encoding="utf-8"), parser="lalr")
    tree = parser.parse(text)
    data = ConfigTransformer().transform(tree)
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False)


def main() -> None:
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(description="Транслятор в YAML (Вар. 30)")
    parser.add_argument("-i", "--input", required=True, help="Входной файл")
    args = parser.parse_args()

    try:
        raw = Path(args.input).read_text(encoding="utf-8")
        print(translate(raw), end="")
    except (OSError, LarkError, ValueError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

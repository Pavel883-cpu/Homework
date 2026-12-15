import sys
import yaml
from lark import Lark, Tree, Token

with open("src/grammar.lark", "r", encoding="utf-8") as f:
    grammar = f.read()

parser = Lark(grammar, parser="earley")
CONSTANTS = {}

def extract_value(node):
    """Рекурсивно достает значение из узла."""
    if isinstance(node, Tree):
        if node.data == "value":
            return extract_value(node.children[0])
        if node.data == "number":
            return float(node.children[0].value)
        if node.data == "array":
            res = []
            for child in node.children:
                res.append(extract_value(child))
            return res
        if node.data == "const_ref":
            name = str(node.children[0])
            if name not in CONSTANTS:
                err = f"Константа '{name}' не объявлена!"
                raise ValueError(err)
            return CONSTANTS[name]
            
    if isinstance(node, Token):
        if node.type == "NUMBER":
            return float(node.value)
        return str(node.value)
        
    return node

def main():
    """Точка входа."""
    input_text = sys.stdin.read()
    if not input_text.strip():
        print("Ошибка: пустой ввод.")
        sys.exit(1)

    try:
        tree = parser.parse(input_text)
        result_dict = {}
        
        for statement in tree.children:
            if not isinstance(statement, Tree):
                continue
            if not statement.children:
                continue
                
            child = statement.children[0]
            
            if child.data in ("const_decl", "key_value"):
                name = str(child.children[0])
                value = extract_value(child.children[1])
                CONSTANTS[name] = value
                result_dict[name] = value
                
        yaml_str = yaml.dump(
            result_dict, 
            default_flow_style=False, 
            allow_unicode=True
        )
        print(yaml_str)

    except Exception as e:
        err_msg = f"ОШИБКА ПАРСИНГА: {e}"
        print(err_msg)
        sys.exit(1)

if __name__ == "__main__":
    main()
import subprocess
import sys

def test_game_config():
    """Тест конфигурации игры."""
    with open("examples/game.conf", "r") as f:
        input_data = f.read()

    result = subprocess.run(
        [sys.executable, "src/main.py"],
        input=input_data,
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
    assert "width: 1920.0" in result.stdout
    assert "10.0" in result.stdout

def test_constants_substitution():
    """Тест подстановки констант."""
    with open("examples/constants.conf", "r") as f:
        input_data = f.read()

    result = subprocess.run(
        [sys.executable, "src/main.py"],
        input=input_data,
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
    assert "100.0" in result.stdout
    assert "2.5" in result.stdout
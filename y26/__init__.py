from pathlib import Path

def read_input(day: int) -> list[str]:
    path = Path(__file__).parent / 'input' / f'day{day}.txt'
    return path.read_text().splitlines()

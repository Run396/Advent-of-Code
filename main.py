import importlib
import sys

def main():
    day = int(sys.argv[1])
    mod = importlib.import_module(f'y26.day{day}')
    print(mod.execute())


if __name__ == "__main__":
    main()

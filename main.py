"""The Worst Pizza Topping — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The pitch: a terrible topping sold with a straight face — pickled ice cream on anchovy crust, sweet and salty, legally a cry for help.
TEXT = "New topping: pickled ice cream on anchovy crust — sweet, salty, and legally classified as a cry for help."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()

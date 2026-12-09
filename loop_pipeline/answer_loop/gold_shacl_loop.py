"""Run the answer loop with Gold SHACL feedback after vocabulary conversion."""

from .runner import main

if __name__ == "__main__":
    main(gold_in_loop=True)

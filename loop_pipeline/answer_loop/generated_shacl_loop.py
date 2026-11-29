"""Run the answer loop with generated SHACL feedback and a final Gold check."""

from .runner import main

if __name__ == "__main__":
    main(gold_in_loop=False)

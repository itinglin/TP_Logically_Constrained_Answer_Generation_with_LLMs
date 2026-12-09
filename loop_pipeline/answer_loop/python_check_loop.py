"""Run the answer loop with the independent Python rule check (no SHACL) and a final Gold check."""

from .runner import main

if __name__ == "__main__":
    main(check="python")

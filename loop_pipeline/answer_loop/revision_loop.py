"""Run the C+R answer loop: generated SHACL feedback, the model may revise its own SHACL, final Gold check."""

from .runner import main

if __name__ == "__main__":
    main(check="loop1", revisable=True)

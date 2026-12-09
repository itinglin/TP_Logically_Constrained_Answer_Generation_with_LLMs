"""Run the C+R answer loop: generated SHACL feedback, the model may revise its own SHACL, final Gold check."""

from .runner import main

if __name__ == "__main__":
    main(gold_in_loop=False, revisable=True)

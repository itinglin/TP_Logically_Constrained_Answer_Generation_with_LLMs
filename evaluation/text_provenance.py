"""Text fingerprints that tolerate LF/CRLF only, without weakening content checks."""

import hashlib


def text_hash(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def hash_matches(value, path):
    if not isinstance(value, str):
        return False
    data = path.read_bytes()
    lf = data.replace(b"\r\n", b"\n")
    return value in {hashlib.sha256(v).hexdigest() for v in (data, lf, lf.replace(b"\n", b"\r\n"))}


def inputs_match(assessment, paths):
    inputs = assessment.get("inputs")
    if not isinstance(inputs, dict):
        return False
    return all(isinstance(inputs.get(k), dict) and hash_matches(inputs[k].get("sha256"), path)
               for k, path in paths.items())

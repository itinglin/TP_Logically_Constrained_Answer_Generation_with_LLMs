"""Readable explanations of Turtle syntax errors (for feedback to the LLM and for the logs).

rdflib reports where parsing failed, which is often one line after the real mistake
(e.g. a statement that ends with ';' instead of '.' is reported at the next subject).
explain() finds the line, shows the lines around it and names the most likely cause.
"""
import re

_LINE = re.compile(r"\bline (\d+)\b")
_REASON = re.compile(r"Bad syntax \(([^)]*)\)")
_PREFIX = re.compile(r"[Pp]refix\s+\"?([\w\-]*):?\"?\s+not bound")
_NEW_SUBJECT = re.compile(r"^(?:[A-Za-z][\w\-]*)?:[\w\-]|^<|^\[|^_:")
_INLINE_PREFIX = re.compile(r"(?:^|\s)([A-Za-z][\w\-]*)?:\s+(<[^>\s]*>)")
_PREDICATE = re.compile(r"^(?:a\s|(?:[A-Za-z][\w\-]*)?:[\w\-]+\s|<[^>]*>\s)")


def _significant(lines, i):
    """Index of the last line before i that is not blank and not only a comment."""
    j = i - 1
    while j >= 0 and (not lines[j].strip() or lines[j].strip().startswith("#")):
        j -= 1
    return j


def _strip_comment(line):
    """Line without a trailing # comment (a # inside <...> or "..." is kept)."""
    out, in_iri, in_str = [], False, False
    for ch in line:
        if ch == "<" and not in_str:
            in_iri = True
        elif ch == ">" and not in_str:
            in_iri = False
        elif ch == '"' and not in_iri:
            in_str = not in_str
        elif ch == "#" and not in_iri and not in_str:
            break
        out.append(ch)
    return "".join(out).rstrip()


def explain(text, error):
    """-> {"line": int|None, "reason": str, "hint": str|None, "context": str}"""
    error = " ".join(str(error).split())
    lines = text.splitlines()
    m = _LINE.search(error)
    line_no = int(m.group(1)) if m else None
    r = _REASON.search(error)
    reason = r.group(1) if r else re.sub(r"b'|'\^b'|\\n", " ", error)[:200]
    hint, mark = None, set()

    p = _PREFIX.search(error)
    if p:
        hint = f'The prefix "{p.group(1)}:" is used but not declared. Add an @prefix line for it at the top.'

    if line_no and 1 <= line_no <= len(lines) and not hint:
        i = line_no - 1
        mark.add(i)
        cur = lines[i]
        decl = _INLINE_PREFIX.search(_strip_comment(cur))
        if decl and not cur.lstrip().lower().startswith(("@prefix", "prefix")):
            # e.g.  sh:prefixes : <http://example.org/bookshelf#> ;
            name = decl.group(1) or ""
            hint = (f"Line {line_no} declares the prefix '{name}:' in the middle of a statement "
                    f"('{decl.group(0).strip()}'). Turtle cannot do that. For a SPARQL query, remove this line "
                    f"and write the declaration as the first line inside the \"\"\" query instead:\n"
                    f"      PREFIX {name}: {decl.group(2)}")
    if line_no and 1 <= line_no <= len(lines) and not hint:
        i = line_no - 1
        cur = lines[i]
        prev_i = _significant(lines, i)
        prev = _strip_comment(lines[prev_i]) if prev_i >= 0 else ""
        starts_subject = bool(_NEW_SUBJECT.match(cur)) and not cur[:1].isspace()
        if prev_i >= 0 and starts_subject and prev.endswith((";", ",")):
            hint = (f"Line {prev_i + 1} ends with '{prev[-1]}', so Turtle expects more of the same statement, "
                    f"but line {line_no} starts a new statement. End line {prev_i + 1} with '.' instead.")
            mark.add(prev_i)
        elif prev_i >= 0 and starts_subject and prev and not prev.endswith((".", "[", "(", ",", ";")):
            hint = f"The statement that ends on line {prev_i + 1} has no final '.'."
            mark.add(prev_i)
        elif (prev_i >= 0 and cur[:1].isspace() and _PREDICATE.match(cur.strip())
              and prev and not prev.endswith((";", ",", "[", "(", "."))
              and text[: sum(len(l) + 1 for l in lines[:i])].count('"""') % 2 == 0):
            # e.g. sh:select """ ... """  followed by  sh:message "..." on the next line
            hint = (f"Line {prev_i + 1} ends a value, and line {line_no} starts the next property of the same "
                    f"node, but there is no ';' between them. End line {prev_i + 1} with ' ;'"
                    + (" (after the closing \"\"\")" if prev.endswith('"""') else "") + ".")
            mark.add(prev_i)
        elif text[: sum(len(l) + 1 for l in lines[:i])].count('"""') % 2 == 1:
            hint = 'A """ string (e.g. a SPARQL query) opened before this line is not closed.'

    context = ""
    if line_no and lines:
        lo, hi = max(0, line_no - 6), min(len(lines), line_no + 1)
        context = "\n".join(f"{'>>' if k in mark else '  '} {k + 1:4d} | {lines[k]}" for k in range(lo, hi))
    return {"line": line_no, "reason": reason, "hint": hint, "context": context}


def describe(what, info):
    """Feedback text for one syntax error ('The SHACL' / 'The ontology')."""
    out = [f"{what} is not valid Turtle"
           + (f" (the parser stopped at line {info['line']}: {info['reason']})." if info["line"] else f": {info['reason']}.")]
    if info["hint"]:
        out.append("Most likely cause: " + info["hint"])
    if info["context"]:
        out.append("The lines around the error (line numbers of your section):\n" + info["context"])
    return "\n".join(out)


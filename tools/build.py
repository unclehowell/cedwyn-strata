#!/usr/bin/env python3
"""Write public/data/story.txt (the { } brace version) from public/data/story.json.
The page reads story.json directly; edit it, then run: python3 tools/build.py"""
import html, json, pathlib, textwrap
R = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((R/'public/data/story.json').read_text('utf-8'))
def wrap(s, i): return textwrap.fill(s, 90, initial_indent=i, subsequent_indent=i)
LAB = (('why','Why it matters'),('past','Pattern in past events'),('future','Bearing on future events'),('parallel','Parallel events'))
def txt(n, k=0):
    i = '  '*k
    out = [f"{i}{n['title']} ({n['date']}) [{n['status']}]", wrap(n['summary'], i)]
    out += [wrap(f"{l}: {n['context'][key]}", i+'  · ') for key, l in LAB]
    if n['sources']: out.append(wrap('Sources: '+'; '.join(n['sources']), i+'  · '))
    for c in n['children']: out += [i+'  {', txt(c, k+2), i+'  }']
    return '\n'.join(out)
text = ("LLANDOUGH — THE CEMETERY, THE FARM AND THE LAW\nEach { } is a tangent you can drill into. "
        "Statuses: Document, Published, Court record, Family account, Open question, Theory.\n"
        "Out of scope: Llandough-juxta-Cowbridge and the Cowbridge-area Great Houses.\n\n" + txt(d) + "\n")
(R/'public/data/story.txt').write_text(text, 'utf-8')
print('wrote public/data/story.txt')

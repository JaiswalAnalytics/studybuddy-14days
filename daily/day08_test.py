import time
from studybuddy.loaders import load_pdf, load_text, load_web
from studybuddy.chains import summarise_stuff, summarise_map_reduce

pdf = load_pdf("data/star_schema.pdf")
notes = load_text("data/my_sql_notes.txt")
web = load_web("https://en.wikipedia.org/wiki/Data_warehouse")

for name, docs in (("PDF", pdf), ("Text", notes), ("Web", web)):
    chars = sum(len(d.page_content) for d in docs)
    print(f"{name}: {len(docs)} document(s), {chars} characters, metadata: {docs[0].metadata}")

for name, function, docs in (("Web, stuff", summarise_stuff, web),
                             ("PDF, map-reduce", summarise_map_reduce, pdf)):
    start = time.time()
    result = function(docs)
    print(f"\n=== {name} ({time.time() - start:.1f}s) ===\n{result}")
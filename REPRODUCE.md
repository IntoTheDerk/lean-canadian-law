# Reproduce this repo from the official sources

Everything generated in this repo comes from two official sources.
No law text or structure was typed by hand, except the conversion
code itself.

## Sources

1. Justice Canada, `laws-lois-xml` (github.com/justicecanada/laws-lois-xml):
   the consolidated federal Acts and regulations as LIMS XML,
   English and French. This repo was built from the clone taken on
   Dec 8, 2026.
2. Justice Laws Website, `laws-lois.justice.gc.ca/eng/const/FullText.html`:
   the official HTML consolidation of the Constitution Acts, 1867 to
   1982. The Constitution Acts are not in the XML repo, so they use
   this separate source. Fetched Dec 8, 2026.

Federal law may be reproduced without charge under the Reproduction
of Federal Law Order, if the copy is not represented as official.
This repo is not an official version.

## Steps

```sh
# 1. Get the sources (about 1.1 GB with history; the XML alone is about 670 MB)
mkdir -p src-data
sh tools/fetch-source.sh  # uses docs/source-commit.txt

# The Justice Laws site refuses plain curl; a browser user agent works.
python3 - << 'EOF'
import urllib.request
req = urllib.request.Request(
  "https://laws-lois.justice.gc.ca/eng/const/FullText.html",
  headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36"})
open("src-data/const-fulltext-en.html", "wb").write(urllib.request.urlopen(req, timeout=60).read())
EOF

# 2. Parse the XML into a cache, then generate Lean and results
python3 tools/generate.py parse
python3 tools/generate.py emit
python3 tools/constitution.py src-data/const-fulltext-en.html

# 3. Build and check everything (library, then every shard)
sh tools/build-all.sh
```

`src-data/` is not committed. The generated files it produces are:
`CaLaw/Index.lean`, `CaLaw/Constitution.lean`, `Gen/*.lean`, and
everything under `results/`.

## Toolchain

Lean 4.23.0, Lake 5.0.0, core Lean only. No Mathlib.
Python 3 standard library only, for the generator.

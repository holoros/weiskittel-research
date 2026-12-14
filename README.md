# Aaron Weiskittel research page

`index.html` is the page. It is built from `template.html`, `curate.json` and the CSV files in
[holoros/pubtrack](https://github.com/holoros/pubtrack):

    python3 build.py <pubtrack clone> index.html

`rebuild.yml` rebuilds the page weekly once copied to `.github/workflows/`.

`curate.json` is keyed by pubtrack work_id. `drop` removes duplicates, award records, abstracts and errata;
`other` and `data` move records to those lists. New unclassified records stay hidden until typed or listed there.

Not checked against Crossref: chapter author lists, and Zenodo, Figshare and arXiv DOIs.

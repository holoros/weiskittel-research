# Aaron Weiskittel research page

`index.html` is the page. It is built from `template.html`, `sections.py` (media, tools and program cards),
`curate.json`, `data/` (public GitHub and Zenodo records, refreshed by `fetch.py`) and the CSV files in
[holoros/pubtrack](https://github.com/holoros/pubtrack):

    python3 build.py <pubtrack clone> index.html

`.github/workflows/rebuild.yml` refreshes the data and rebuilds the page weekly.

`curate.json` is keyed by pubtrack work_id. `drop` removes duplicates, award records, abstracts and errata;
`other` and `data` move records to those lists. New unclassified records stay hidden until typed or listed there.

Not checked against Crossref: chapter author lists, and Zenodo, Figshare and arXiv DOIs.

Images and logos in `assets/` belong to their owners. Article first pages and figures are reproduced unmodified
under the Creative Commons license named on the page. Fonts (Source Sans 3, Source Serif 4) are under the SIL Open Font License.

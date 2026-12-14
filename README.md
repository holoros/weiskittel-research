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
under the Creative Commons license named on the page; other article first pages are thumbnails of the author's own papers and remain the publisher's copyright. Fonts (Source Sans 3, Source Serif 4) are under the SIL Open Font License.

Collaborator affiliations in `data/openalex.json` come from OpenAlex. The base map is Natural Earth (world-atlas, us-atlas);
charts use D3 (ISC license) and topojson-client (ISC license). Paper topics are assigned from title keywords in `sections.py`.

## Rotating gallery

`figures.py` rebuilds it weekly from three sources: the figures listed in `gallery.json` (re-read from their repositories, so a redrawn figure updates itself),
image files on recent Zenodo records, and anything dropped in `gallery/`. Add a string to `block` in `gallery.json` to hide an item.
`linkcheck.py` writes `data/linkcheck.json` on each rebuild.

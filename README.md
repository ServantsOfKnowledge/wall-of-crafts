# Wall of Crafts

[![Wall of Crafts: a world map of the crafts in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-crafts/)

**The world’s craft clusters on one wall and one map: weaving and silk villages, potters' towns, toy makers, metalworkers and painters, with every Geographical Indication registered in India. Free, works offline.**

A sister of [Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/), [Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/), [Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/) and [Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/), all gathered on the [Grand Wall of GLAM](https://servantsofknowledge.github.io/grand-wall-of-glam/). A free project of [Servants of Knowledge](https://servantsofknowledge.in/). One static site, no account, no ads, works offline after the first visit.

## Three layers

- **The wall** (`data/crafts.json`, built by `tools/crafts.py`): a hand-picked list, each with what makes it special and how to visit or take part.
- **Wikidata** (`data/world-crafts.json`, built by `tools/world.py crafts`): every item on Wikidata of this kind with a location, refreshed weekly.
- **India’s GI registry** (`data/gi-crafts.json`, built by `tools/gi.py`): every Geographical Indication registered in India, from Wikipedia’s list of the GI Registry, placed at the town in its name or else its state.

All data work runs in GitHub Actions (`.github/workflows/`): the weekly world refresh (Wikidata, the GI registry, cities and states, photos, logos), a daily news feed and a weekly photo copy. Nothing needs to be run by hand.

## Add one

Add a row to `A` (or an event to `DAYS`) in `tools/crafts.py`, run `python3 tools/crafts.py`, and open a pull request. Places added on Wikidata reach the map at the next weekly refresh.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).

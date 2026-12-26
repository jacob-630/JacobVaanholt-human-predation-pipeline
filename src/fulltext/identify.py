"""
Work out which paper in the list a PDF is, whatever the file is called.

Evidence, strongest first: the record_id in the file name, the paper's full title on the first two
pages, its DOI there (the title's words must also be present, because DOIs of cited papers are
printed too), and, only for scans without text, the full title in the file name. The answer has to
point to exactly one paper. Otherwise the PDF is left for a person to decide.
"""
import re
import unicodedata

import pymupdf

# A record_id as file name, also with a copy number: HT_0123, NT_X05, HT_0123 (1)
RECORD_NAME = re.compile(r"((?:HT|HA|NT|NA)_(?:\d{4}|X\d{2,3}))(?:[ _-]?\(?\d{1,2}\)?)?", re.I)
# Documents that print another paper's title: supplements, replies, corrections.
NOT_THE_PAPER = re.compile(r"supportinginfo|"
                           r"supplementary(material|info|data|file)(?!s?(forthisarticle|isavail|areavail))|"
                           r"^(comment|commentary|reply|response)(on|to)|erratum|corrigendum")
MIN_TITLE = 25  # letters; a shorter title could turn up in any paper


def flat(text):
    """Letters and digits only, lower case, without accents or line breaks."""
    text = unicodedata.normalize("NFKD", text or "")
    return re.sub(r"[^a-z0-9]", "", text.lower())


def words(text):
    """The set of words of four letters or more, without accents. Words split across lines are joined."""
    text = unicodedata.normalize("NFKD", re.sub(r"-\s*\n\s*", "", text or "")).lower()
    return set(re.findall(r"[^\W\d_]{4,}", re.sub(r"[\u0300-\u036f]", "", text)))


def title_overlap(title, text):
    """Share of the title's words found in the text, or None if the title has no usable words."""
    wanted = words(title)
    return len(wanted & words(text)) / len(wanted) if wanted else None


def identify(path, papers):
    """Return (record_id or None, how it was matched or why it wasn't)."""
    by_name = RECORD_NAME.fullmatch(path.stem)
    if by_name:
        rid = by_name.group(1).upper()
        if any(p["record_id"] == rid for p in papers):
            return rid, "file name"
        return None, f"{rid} is not in the list"
    try:
        with pymupdf.open(path) as doc:
            pages = [doc[i].get_text() for i in range(min(2, len(doc)))]
            info = " ".join(str(v) for v in (doc.metadata or {}).values() if v)
    except Exception as err:
        return None, f"can't be opened: {err}"
    text = "\n".join(pages)
    page_texts = [flat(p) for p in pages]
    all_text = flat(text + " " + info)

    if page_texts and NOT_THE_PAPER.search(page_texts[0][:300]):
        return None, "looks like a supplement, reply or correction"

    def by_title(where):
        """Ids of the papers whose full title appears in the text `where`."""
        return {p["record_id"] for p in papers
                if len(flat(p["title"])) >= MIN_TITLE and flat(p["title"]) in where}

    dois = set()
    for p in papers:
        if p["doi"]:
            # The next character must not continue the DOI (…/wlb.0066 is not …/wlb.00660).
            pattern = r"\s*".join(map(re.escape, p["doi"])) + r"(?![\w])"
            if re.search(pattern, text + "\n" + info, re.I) and \
                    (title_overlap(p["title"], text) or 0) >= 0.6:
                dois.add(p["record_id"])

    # The first page with a match counts. A title on page 2 is only used if page 1 has none.
    titles = next((t for t in map(by_title, page_texts) if t), set())
    both = titles & dois
    # Go from strongest to weakest evidence. Two or more candidates means a person decides.
    for found, how in ((both, "title and DOI"), (titles, "title"), (dois, "DOI")):
        if len(found) == 1:
            return found.pop(), how
        if found:
            return None, f"could be {' or '.join(sorted(found))}"
    # Almost no text: a scan. Only its file name is left to go by.
    if len(all_text) < 200:
        named = by_title(flat(path.stem))
        if len(named) == 1:
            return named.pop(), "title in the file name (scan)"
        return None, "scan without text"
    return None, "no title or DOI from the list on the first two pages"

import wikipedia
import re


def retrieve_wikipedia(term: str) -> str:
    """
    Retrieve general medical knowledge from Wikipedia.
    Free — no key required. Used as fallback when APIs return nothing.
    """
    try:
        wikipedia.set_lang("en")

        # search first to get best matching article
        search_results = wikipedia.search(term, results=3)
        if not search_results:
            return f"No Wikipedia results for: {term}"

        # try the top result, fall back if disambiguation
        for candidate in search_results:
            try:
                page    = wikipedia.page(candidate, auto_suggest=False)
                summary = wikipedia.summary(candidate, sentences=5, auto_suggest=False)

                # clean up
                summary = re.sub(r"\s+", " ", summary).strip()

                return (
                    f"Source: Wikipedia — {page.title}\n"
                    f"URL: {page.url}\n\n"
                    f"{summary}"
                )
            except wikipedia.exceptions.DisambiguationError:
                continue
            except wikipedia.exceptions.PageError:
                continue

        return f"Wikipedia: Could not retrieve a clear article for '{term}'."

    except Exception as e:
        return f"Wikipedia error: {str(e)}"

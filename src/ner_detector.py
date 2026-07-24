import spacy

nlp = spacy.load("en_core_web_sm")


BLACKLIST = {
    "Offer",
    "Issue",
    "Company",
    "Companies",
    "Prospectus",
    "Equity",
    "Equity Shares",
    "Shares",
    "Board",
    "Act",
    "Government",
    "India",
    "SEBI",
    "BSE",
    "NSE",
    "Registrar",
    "Stock Exchange",
    "Offer for Sale",
}
def detect_entities(doc):

    persons = set()
    companies = set()
    locations = set()

    for para in doc.paragraphs:

        text = para.text.strip()

        if not text:
            continue

        document = nlp(text)

        for entity in document.ents:

            entity_text = entity.text.strip()

            # Ignore empty or very short text
            if len(entity_text) < 3:
                continue

            # Ignore common non-PII words
            if entity_text in BLACKLIST:
                continue

            # Detect Person Names
            if entity.label_ == "PERSON":

                # Ignore single-word names
                if len(entity_text.split()) >= 2:
                    persons.add(entity_text)

            # Detect Organizations
            elif entity.label_ == "ORG":

                companies.add(entity_text)

            # Detect Locations
            elif entity.label_ in ["GPE", "LOC"]:

                locations.add(entity_text)

    return persons, companies, locations
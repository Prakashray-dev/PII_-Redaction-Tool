import re


def detect_pattern(doc, pattern):
    """
    Detect all matches of a regex pattern
    from every paragraph in the document.
    """

    results = []

    for para in doc.paragraphs:
        matches = re.findall(pattern, para.text)

        if matches:
            results.extend(matches)

    return list(set(results))

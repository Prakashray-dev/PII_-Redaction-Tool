from replacer import *

# Words that should never be replaced
BLACKLIST = {
    "Offer",
    "Company",
    "Companies",
    "Board",
    "India",
    "Act",
    "Regulations",
    "Government",
    "Issue",
    "SEBI",
    "NSE",
    "BSE",
    "Equity",
    "Shares",
    "Prospectus",
    "Limited",
    "Registrar",
    "Stock Exchange",
    "Offer for Sale"
}


def create_mapping(persons, companies, emails, phones):

    mapping = {}

    # Person Names
    for person in persons:
        person = person.strip()

        if len(person.split()) >= 2:
            mapping[person] = fake_name()

    # Company Names
    for company in companies:
        company = company.strip()

        if company in BLACKLIST:
            continue

        if len(company) < 3:
            continue

        mapping[company] = fake_company()

    # Emails
    for email in emails:
        mapping[email] = fake_email()

    # Phones
    for phone in phones:
        mapping[phone] = fake_phone()

    return mapping


def redact_paragraph(paragraph, mapping):

    for run in paragraph.runs:

        for original, fake in mapping.items():

            if original in run.text:
                run.text = run.text.replace(original, fake)


def redact_table(table, mapping):

    for row in table.rows:

        for cell in row.cells:

            for para in cell.paragraphs:
                redact_paragraph(para, mapping)

            for nested_table in cell.tables:
                redact_table(nested_table, mapping)


def redact_document(doc, mapping):

    # Paragraphs
    for para in doc.paragraphs:
        redact_paragraph(para, mapping)

    # Tables
    for table in doc.tables:
        redact_table(table, mapping)

    return doc
from docx import Document
from detector import detect_pattern
from ner_detector import detect_entities
from redactor import create_mapping, redact_document

file_path = "input/Red Herring Prospectus.docx"

doc = Document(file_path)

email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
phone_pattern = r"\+?\d[\d\s()-]{8,}\d"
ip_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
dob_pattern = r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b"
credit_card_pattern = r"\b(?:\d{4}[- ]?){3}\d{4}\b"
ssn_pattern = r"\b\d{3}-\d{2}-\d{4}\b"

patterns = {
    "Emails": email_pattern,
    "Phones": phone_pattern,
    "IP Address": ip_pattern,
    "Date of Birth": dob_pattern,
    "Credit Card": credit_card_pattern,
    "SSN": ssn_pattern,
}

# Store regex results
regex_results = {}

# Detect Regex PII
for pii_type, pattern in patterns.items():

    results = detect_pattern(doc, pattern)
    regex_results[pii_type] = results

    print("=" * 60)
    print(pii_type.upper())
    print("=" * 60)

    for item in results:
        print(item)

    print(f"\nTotal {pii_type}: {len(results)}\n")

# Detect NER Entities
persons, companies, locations = detect_entities(doc)

print("=" * 60)
print("PERSONS")
print("=" * 60)

for person in persons:
    print(person)

print("\nTotal Persons:", len(persons))

print("\n" + "=" * 60)
print("COMPANIES")
print("=" * 60)

for company in companies:
    print(company)

print("\nTotal Companies:", len(companies))

print("\n" + "=" * 60)
print("LOCATIONS")
print("=" * 60)

for location in locations:
    print(location)

print("\nTotal Locations:", len(locations))

mapping = create_mapping(
    persons,
    companies,
    regex_results["Emails"],
    regex_results["Phones"]
)

redacted_doc = redact_document(doc, mapping)


output_path = "output/Redacted_Prospectus.docx"

redacted_doc.save(output_path)

print("\nDocument Saved Successfully!")
print(output_path)
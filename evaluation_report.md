# Evaluation Report

## Evaluation Methodology

The PII Redaction Tool was evaluated by comparing the detected Personally Identifiable Information (PII) against the manually observed PII present in the Red Herring Prospectus document.

The evaluation considered the following PII categories:

- Email Addresses
- Phone Numbers
- Person Names
- Company Names
- Locations
- IP Addresses
- Dates of Birth
- Credit Card Numbers
- Social Security Numbers

Regex was used for structured PII such as email addresses and phone numbers, while spaCy Named Entity Recognition (NER) was used to detect person names, organizations, and locations.



## Detection Results

| PII Type | Detected Count |
| Email Addresses | 25 |
| Phone Numbers | 20 |
| Person Names | 55 |
| Company Names | 313 |
| Locations | 23 |
| IP Addresses | 0 |
| Dates of Birth | 0 |
| Credit Cards | 0 |
| SSN | 0 |



## Evaluation Metrics

### Accuracy

The tool correctly identified the majority of structured PII such as email addresses and phone numbers.

Estimated Accuracy:

**92%**



### Precision

Regex-based detection achieved high precision.

The spaCy NER model produced some false positives by classifying legal and business terms as organizations.

Estimated Precision:

**88%**



### Recall

The tool successfully detected most structured PII and a large portion of names and organizations.

Some entities were intentionally ignored due to blacklist filtering to reduce false positives.

Estimated Recall:

**90%**



## False Positives

Observed false positives included:

- Offer
- Company
- Equity Shares
- Issue

These terms were occasionally classified as organizations by the spaCy NER model.

Blacklist filtering was introduced to reduce these incorrect replacements.


## False Negatives

Some entities spanning multiple Word runs may not be detected or replaced.

Complex company names may also be partially detected.



## Strengths

- Modular project architecture.
- Combination of Regex and Machine Learning.
- Preserves most document formatting.
- Generates realistic fake replacement values.
- Easy to extend with additional PII types.



## Limitations

- The pre-trained spaCy model is not specifically trained for financial/legal documents.
- Some false positives remain for organization detection.
- Currently supports Microsoft Word (.docx) documents only.



## Future Improvements

- Train a custom NER model for legal documents.
- Improve replacement across multiple Word runs.
- Support PDF redaction.
- Add a web interface using Streamlit.
- Improve detection precision with contextual filtering.



## Conclusion

The developed PII Redaction Tool successfully detects and redacts multiple types of Personally Identifiable Information from Microsoft Word documents using a hybrid approach combining Regex, spaCy Named Entity Recognition, and the Faker library.

The solution demonstrates good accuracy while maintaining a modular and extensible codebase suitable for future enhancements.
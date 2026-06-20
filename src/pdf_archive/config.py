"""Domain configuration for PDF Document Archive and Indexer."""

TITLE = 'PDF Document Archive and Indexer'
PROBLEM = 'Businesses waste time finding contracts, invoices, and reports stored across folders.'
TARGET_CUSTOMERS = 'Accounting offices, property managers, legal support teams, and small administrations.'
FIELDS = {'document_id': 'str', 'filename': 'str', 'category': 'str', 'pages': 'float', 'year': 'float', 'confidential': 'float'}
DERIVED_FIELDS = []
KPI_DEFINITIONS = [{'label': 'Documents', 'op': 'count'}, {'label': 'Total pages', 'op': 'sum', 'field': 'pages'}, {'label': 'Confidential files', 'op': 'sum', 'field': 'confidential'}]
ALERT_RULES = [{'field': 'confidential', 'op': 'gt', 'value': 0, 'message': 'Confidential document requires controlled access'}]
SAMPLE_RECORDS = [{'document_id': 'DOC-001', 'filename': 'supplier-contract.pdf', 'category': 'Contracts', 'pages': 12, 'year': 2026, 'confidential': 1}, {'document_id': 'DOC-002', 'filename': 'may-invoices.pdf', 'category': 'Invoices', 'pages': 28, 'year': 2026, 'confidential': 0}]

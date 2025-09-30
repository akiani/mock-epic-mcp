"""MCP tool handlers."""
from .allergies import handle_list_allergies, handle_get_allergy_details
from .medications import handle_list_medications, handle_get_medication_details
from .conditions import handle_list_conditions, handle_get_condition_details
from .clinical_notes import handle_list_clinical_notes, handle_get_clinical_note_details
from .attachments import handle_get_attachment
from .labs import handle_list_labs, handle_get_lab_details
from .vitals import handle_list_vitals, handle_get_vital_details
from .procedures import handle_list_procedures, handle_get_procedure_details
from .search import handle_search

__all__ = [
    "handle_list_allergies",
    "handle_get_allergy_details",
    "handle_list_medications",
    "handle_get_medication_details",
    "handle_list_conditions",
    "handle_get_condition_details",
    "handle_list_clinical_notes",
    "handle_get_clinical_note_details",
    "handle_get_attachment",
    "handle_list_labs",
    "handle_get_lab_details",
    "handle_list_vitals",
    "handle_get_vital_details",
    "handle_list_procedures",
    "handle_get_procedure_details",
    "handle_search",
]

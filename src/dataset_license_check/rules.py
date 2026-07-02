from __future__ import annotations

from dataset_license_check.models import Rule

PROJECT_NAME = 'dataset-license-check'
SUMMARY = (
              'Audit dataset license notes for usage rights, attribution, and commercia'
              'l limits.'
          )
SAMPLE_RISK = 'license unknown attribution missing commercial unknown'
SAMPLE_CLEAN = 'license cc-by attribution required commercial allowed'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='unknown-license',
        severity='high',
        pattern='license\\s+(unknown|missing|none)',
        message='dataset license unknown',
        recommendation='resolve license before use',
    ),
    Rule(
        code='missing-attribution',
        severity='medium',
        pattern='attribution\\s+(missing|none|unknown)',
        message='attribution requirements missing',
        recommendation='document attribution',
    ),
    Rule(
        code='commercial-unknown',
        severity='low',
        pattern='commercial\\s+unknown',
        message='commercial use unclear',
        recommendation='check commercial rights',
    ),
)

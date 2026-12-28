
# ICU SENTINEL
# STAGE 2 — CLINICAL OUTCOME PROTOCOL
## Version 0.3 — Controlled Clinical Clarification Draft

Status: PROVISIONAL
Clinical validation: NOT PERFORMED
MIMIC-IV implementation: PENDING
Model development: NOT AUTHORISED BY THIS DOCUMENT

---

## 1. Purpose

Stage 2 investigates subsequent clinically meaningful organ-system
deterioration among patients prioritised by Stage 1.

The six target systems are:

1. Cardiovascular
2. Respiratory
3. Renal
4. Neurological (Brain)
5. Coagulation / Hemostasis
6. Hepatic (Liver)

Stage 2 is not restricted to sepsis-related deterioration.

Independent safety monitoring must continue for every ICU patient,
including patients not flagged by Stage 1.

## 2. Clinical reference framework

The primary common reference framework is the 2025 SOFA-2
(Sequential Organ Failure Assessment 2) consensus publication.

SOFA-2 retains six organ-system domains and updates the original
SOFA framework to reflect contemporary ICU treatments and organ
support.

Important distinction:
SOFA-2 is an organ dysfunction assessment framework. It is not
itself a future deterioration prediction model.

Its standard assessment uses the maximum score within a 24-hour
period. This must not be applied retrospectively as an hourly
prediction label if it incorporates observations after the
prediction landmark.

Organ-specific clinical definitions must supplement SOFA-2
where appropriate.

## 3. General outcome principles

For every organ system:

- Distinguish pre-existing dysfunction from new or worsening
  dysfunction during the observation period.
- Establish baseline organ function before each prediction landmark.
- Use only observations and information available at the relevant
  outcome time.
- Retain measurement time and information-availability time
  separately where available.
- Preserve outcome onset and confirmation times separately.
- Do not equate a single abnormal measurement with organ failure.
- Account for treatment effects and clinical interventions.
- Do not interpret missing measurements as normal physiology.
- Distinguish insufficient evidence from absence of deterioration.
- Record competing events and incomplete follow-up separately.

The final prediction horizon, event confirmation rules, minimum
severity, and minimum duration remain to be determined.

## 4. Organ-system outcome candidates

### 4.1 Cardiovascular

Clinical objective:
Identify new or worsening cardiovascular dysfunction and
circulatory support requirements.

Candidate evidence:
- New or worsening hypotension.
- Increasing vasopressor or inotrope support.
- New mechanical circulatory support.
- Relevant mean arterial pressure trends.

Reference:
- SOFA-2 cardiovascular domain.
- Established critical-care assessment of circulatory dysfunction.

Important safeguards:
- Distinguish drug administration from the clinical indication.
- Account for dose, duration, combination therapy and timing.
- Consider treatment limitations and mechanical support.
- Do not define deterioration using an isolated blood-pressure
  measurement alone.

MIMIC-IV candidates:
CHARTEVENTS and INPUTEVENTS, with medication and intervention
mapping required.

### 4.2 Respiratory

Clinical objective:
Identify new or worsening impairment of oxygenation or respiratory
function and increasing respiratory support.

Candidate evidence:
- PaO2/FiO2 or appropriately supported SpO2/FiO2.
- Increasing oxygen requirements.
- New or escalating ventilatory support.
- Relevant respiratory support and ECMO information.
- ARDS as a possible separately defined clinical outcome.

References:
- SOFA-2 respiratory domain.
- Berlin definition of ARDS (2012), where applicable.

Important safeguards:
- Account for FiO2 measurement and timing.
- Distinguish oxygenation impairment from support escalation.
- Do not diagnose ARDS from an oxygenation ratio alone.
- The Berlin definition requires additional clinical and
  radiological criteria.

MIMIC-IV candidates:
CHARTEVENTS, INPUTEVENTS and relevant PROCEDUREEVENTS.
Radiological and ventilator information require availability
and completeness assessment.

### 4.3 Renal

Clinical objective:
Identify new or worsening acute kidney injury and severe renal
dysfunction.

Primary clinical reference:
KDIGO Acute Kidney Injury criteria.

Candidate evidence:
- Serum creatinine change from an appropriate baseline.
- Reduced urine output over the specified time window.
- Renal replacement therapy.
- Progression in KDIGO AKI stage.

KDIGO diagnostic criteria include:
- Serum creatinine increase of at least 0.3 mg/dL within 48 hours;
- Serum creatinine increase to at least 1.5 times baseline within
  the preceding 7 days; or
- Urine output below 0.5 mL/kg/hour for at least 6 hours.

Important safeguards:
- Baseline creatinine selection must be explicitly defined.
- Account for body weight and reliable urine-output coverage.
- Distinguish chronic kidney dysfunction from acute deterioration.
- Distinguish renal replacement therapy for renal indications
  from its use for other purposes.

MIMIC-IV candidates:
LABEVENTS, OUTPUTEVENTS, INPUTEVENTS and relevant procedures.

### 4.4 Neurological (Brain)

Clinical objective:
Identify new or worsening impairment of consciousness or
neurological function.

Candidate evidence:
- Declining Glasgow Coma Scale (GCS).
- New or worsening impairment of consciousness.
- Delirium when supported by an appropriate documented assessment.
- Relevant neurological observations.

References:
- SOFA-2 Brain domain.
- Glasgow Coma Scale.
- Validated ICU delirium assessment methods, including CAM-ICU.

Important safeguards:
- Sedation and neuromuscular blockade can affect assessment.
- Prefer the last valid pre-sedation neurological assessment
  where appropriate.
- Do not interpret missing GCS as normal.
- Delirium medication alone must not be treated as proof of
  delirium onset.
- Distinguish delirium from coma and other neurological conditions.

MIMIC-IV candidates:
CHARTEVENTS and medication records. Actual documentation coverage
for GCS, delirium assessments and sedation must be verified.

### 4.5 Coagulation / Hemostasis

Clinical objective:
Identify new or worsening clinically meaningful hemostatic
dysfunction.

Candidate evidence:
- Declining platelet count.
- Prolonged prothrombin time or abnormal INR.
- Fibrinogen abnormalities.
- D-dimer or other fibrin-related markers.
- Clinically defined disseminated intravascular coagulation (DIC).

References:
- SOFA-2 Hemostasis domain.
- International Society on Thrombosis and Haemostasis (ISTH)
  DIC criteria, including its 2025 updated scoring communication.

Important safeguards:
- Thrombocytopenia alone does not establish DIC.
- Consider the clinical context and underlying conditions.
- Account for anticoagulants, transfusions and other interventions.
- Assay-specific differences and missing coagulation tests must
  be considered.
- DIC must not be inferred from an incomplete laboratory score.

MIMIC-IV candidates:
LABEVENTS and relevant medication and procedure records.
D-dimer, fibrinogen and coagulation-test coverage must be assessed.

### 4.6 Hepatic (Liver)

Clinical objective:
Identify new or worsening hepatic dysfunction.

Candidate evidence:
- Increasing total bilirubin.
- Changes in other relevant liver-function measurements.
- Clinically documented acute hepatic dysfunction or failure.

Reference:
- SOFA-2 Liver domain.
- Appropriate specialist clinical definitions for any separately
  defined acute liver failure outcome.

Important safeguards:
- Elevated AST or ALT alone does not establish liver failure.
- Distinguish pre-existing chronic liver disease from acute change.
- Account for baseline bilirubin and relevant clinical context.
- Do not diagnose acute liver failure using bilirubin alone.

MIMIC-IV candidates:
LABEVENTS and relevant clinical records.
The availability of measurements and documentation must be assessed.

## 5. Baseline and new-onset deterioration

For every organ system, the protocol must distinguish:

1. No established dysfunction at baseline, followed by new dysfunction.
2. Pre-existing dysfunction followed by measurable worsening.
3. Persistent dysfunction without demonstrable worsening.
4. Recovery or improvement.
5. Indeterminate status because evidence is insufficient.

A patient with pre-existing dysfunction must not automatically
be classified as having new deterioration.

The baseline period and worsening criteria must be defined
separately for each organ system.

## 6. Outcome timing and prediction safeguards

The following must be retained wherever available:

- Prediction landmark.
- Baseline organ-function assessment time.
- Relevant measurement time.
- Information-availability time.
- First qualifying deterioration time.
- Confirmation time.
- Treatment or support initiation time.
- ICU discharge and death times.
- End of reliable observation.

Future measurements must never enter earlier prediction features.

Outcome derivation must remain separate from feature engineering.

The 24-hour SOFA-2 assessment window must not be used to create
earlier hourly labels through retrospective information leakage.

A separate temporal outcome derivation strategy is required.

## 7. MIMIC-IV data mapping

Official dataset:
MIMIC-IV version 3.1.

Potential source tables:

| Data source | Potential use |
|---|---|
| ICU CHARTEVENTS | Vital signs, neurological assessments, ventilator information |
| ICU INPUTEVENTS | Medication and fluid administration |
| ICU OUTPUTEVENTS | Urine output and other measured outputs |
| ICU PROCEDUREEVENTS | Documented procedures and support |
| Hospital LABEVENTS | Creatinine, bilirubin, blood counts and coagulation tests |
| ICU D_ITEMS | ICU measurement definitions and item identifiers |
| Hospital D_LABITEMS | Laboratory measurement definitions |

No item IDs, measurement thresholds or data coverage assumptions
are approved by this document.

Exact item mapping must be verified against the authorised
MIMIC-IV version and its dictionary tables.

## 8. Stage 2 relationship with Stage 1

- Stage 1 screens eligible patients for future operational
  Sepsis-3 onset.
- Stage 2 performs deeper deterioration analysis among
  Stage 1-flagged patients.
- Stage 2 outcomes are not restricted to sepsis-related events.
- Independent safety surveillance remains active for all patients.
- A patient not flagged by Stage 1 must still be eligible for
  urgent non-sepsis deterioration alerts.

The analytical models remain separate components of one
unified ICU Sentinel command centre.

## 9. Methodological decisions still pending

1. Exact definition of new versus worsening dysfunction for
   each organ system.
2. Baseline assessment period for each system.
3. Minimum severity and duration required for each outcome.
4. Prediction horizon for Stage 2.
5. Outcome confirmation and event timestamp rules.
6. Handling of death, discharge and incomplete follow-up.
7. Treatment-related confounding and ceiling-of-care decisions.
8. Missing measurement and data-coverage requirements.
9. Primary and secondary outcome selection.
10. Patient-level and temporal validation strategy.
11. Clinical review of every operational definition.
12. Feasibility of each outcome using actual MIMIC-IV data.

## 10. Research integrity

- No synthetic data will be used for clinical model training.
- No clinical outcome will be claimed as validated without
  appropriate clinical and methodological review.
- SOFA-2 is a reference framework, not proof of clinical
  deterioration at an individual prediction landmark.
- Retrospective MIMIC-IV results will not establish real-time
  clinical effectiveness.
- The prototype must not claim clinical validation or
  real-device connectivity.

## 11. Principal references

1. Ranzani OT, et al. Development and Validation of the Sequential
   Organ Failure Assessment (SOFA)-2 Score. JAMA. 2025.
   DOI: 10.1001/jama.2025.20516
   https://doi.org/10.1001/jama.2025.20516

2. KDIGO. Clinical Practice Guideline for Acute Kidney Injury.
   Kidney International Supplements. 2012.
   https://kdigo.org/wp-content/uploads/2016/10/KDIGO-2012-AKI-Guideline-English.pdf

3. ARDS Definition Task Force. Acute Respiratory Distress Syndrome:
   The Berlin Definition. JAMA. 2012.
   DOI: 10.1001/jama.2012.5669
   https://doi.org/10.1001/jama.2012.5669

4. ISTH SSC Subcommittee on Disseminated Intravascular Coagulation.
   Updated definition and scoring of disseminated intravascular
   coagulation in 2025.
   https://www.jthjournal.org/article/S1538-7836(25)00220-X/fulltext

5. Johnson A, et al. MIMIC-IV, a freely accessible electronic
   health record dataset. Scientific Data. 2023.
   DOI: 10.1038/s41597-022-01899-x
   https://doi.org/10.1038/s41597-022-01899-x

6. PhysioNet. MIMIC-IV version 3.1 official documentation.
   https://physionet.org/content/mimiciv/3.1/

---

Document status:
PRELIMINARY CLINICAL OUTCOME FRAMEWORK.
No clinical labels generated.
No models trained.
Clinical validation pending.


## 12. Literature verification and methodological clarifications

The principal references in this protocol have been checked
against their published records and official dataset documentation.

### 12.1 SOFA-2 (2025)

Ranzani OT et al. JAMA. 2025;334(23):2090-2103.
DOI: 10.1001/jama.2025.20516

The final score aggregates the maximum points from each of
the six organ systems individually within a 24-hour period.

SOFA-2 was developed to describe organ dysfunction and its
association with ICU mortality.

It must not automatically be interpreted as a validated
hourly future-deterioration outcome.

### 12.2 Missing-data distinction

The published SOFA-2 study used normal-value imputation for
missing day-one measurements and evaluated approaches for
longitudinal missing data.

ICU Sentinel will not automatically adopt this approach
for prediction labels or feature construction.

Missing clinical measurements, unavailable assessments,
and genuinely normal measurements must be distinguished.

A separate missing-data methodology requires justification.

### 12.3 KDIGO

The KDIGO 2012 AKI definition and staging criteria have been
verified against the official guideline.

Baseline creatinine, urine-output measurement, body weight,
observation duration and renal replacement therapy require
explicit operational handling.

### 12.4 ARDS

The Berlin definition requires assessment of timing,
imaging, origin of pulmonary oedema and oxygenation.

An abnormal PaO2/FiO2 ratio alone is insufficient to
establish an ARDS diagnosis.

### 12.5 ISTH DIC 2025

The 2025 ISTH SSC communication proposes an updated DIC
definition and scoring approach.

It must be treated as a published consensus proposal,
not assumed to be a universally adopted mandatory standard.

The final operational definition requires clinical review
and assessment of laboratory availability.

### 12.6 Neurological assessment

The original CAM-ICU validation publication has been verified.

CAM-ICU availability and documentation coverage in MIMIC-IV
must be assessed before selecting delirium as a model outcome.

### 12.7 Dataset verification

The official MIMIC-IV v3.1 documentation confirms the
relevant ICU event tables and hospital laboratory tables.

Exact item identifiers, measurement coverage and timestamp
semantics remain pending inspection of the authorised dataset.

### 12.8 Remaining clinical review

Literature verification does not constitute clinical validation.

The organ-specific outcome definitions, thresholds, baseline
rules, event timing and prediction horizons still require
clinical and methodological review.

Status:
LITERATURE REFERENCES VERIFIED — OPERATIONAL OUTCOMES PENDING.
No clinical labels generated.
No models trained.
Clinical validation not performed.


---

## 13. Controlled methodological clarifications — Version 0.3

### 13.1 Hemostatic dysfunction and DIC are distinct outcomes

The broad SOFA-2 Hemostasis domain must not be treated as
equivalent to a diagnosis of disseminated intravascular
coagulation (DIC).

Potential hemostatic deterioration and separately defined
DIC outcomes must be evaluated as distinct clinical concepts.

The 2025 ISTH SSC updated DIC definition and scoring approach
may inform a separately specified DIC outcome. Its applicability,
required laboratory measurements and clinical context require
further review.

Incomplete laboratory evidence must not be used to establish
DIC.

### 13.2 Neurological outcome categories

Neurological deterioration must distinguish the following
clinical categories:

1. Deterioration in level of consciousness, including changes
   in valid GCS assessments.
2. Delirium identified through an appropriate validated
   assessment, such as CAM-ICU.
3. Coma or profound impairment of consciousness.
4. Other clinically documented neurological deterioration.

These categories must not automatically be combined into
one outcome.

Sedation, neuromuscular blockade and other assessment limitations
must be considered before interpreting neurological observations.

Delirium remains a candidate separately assessed outcome.
Its inclusion depends on documentation coverage and the
feasibility of reliable temporal identification in MIMIC-IV.

### 13.3 Six organ-system outcomes remain distinct

The six organ-system domains are retained as separate
candidate outcome areas:

- Cardiovascular
- Respiratory
- Renal
- Neurological / Brain
- Coagulation / Hemostasis
- Hepatic / Liver

No composite deterioration endpoint is authorised by this
version.

Any future composite outcome would require an explicit
clinical rationale, prespecified component definitions and
methodological justification.

### 13.4 Stage 2 research population

The primary Stage 2 analytical population is intended to
comprise patients identified by the Stage 1 prioritisation
pathway, subject to separately defined eligibility and
observation requirements.

Stage 2 research findings must be interpreted in the context
of this selected population.

This analytical restriction does not restrict the operational
safety-monitoring scope of ICU Sentinel.

Independent safety surveillance, basic monitoring and urgent
deterioration alerts must remain available for every ICU patient,
including those not flagged by Stage 1.

### 13.5 Temporal separation of outcomes

Each organ-system outcome requires its own operational
definition of baseline, deterioration onset, confirmation
and observation period.

The 24-hour SOFA-2 assessment framework must not be treated
as an automatic hourly event timestamp.

Any future prediction task must use an explicitly defined
prediction landmark and ensure that outcome evidence occurs
after that landmark, without future-information leakage.

### 13.6 Additional neurological reference

Ely EW, Inouye SK, Bernard GR, et al.
Delirium in Mechanically Ventilated Patients: Validity and
Reliability of the Confusion Assessment Method for the
Intensive Care Unit (CAM-ICU).
JAMA. 2001;286(21):2703–2710.
DOI: 10.1001/jama.286.21.2703.

### 13.7 Additional DIC reference details

Iba T, Levy JH, Maier CL, et al.
Updated definition and scoring of disseminated intravascular
coagulation in 2025: communication from the ISTH SSC
Subcommittee on Disseminated Intravascular Coagulation.
Journal of Thrombosis and Haemostasis. 2025.
DOI: 10.1016/j.jtha.2025.03.038.

### 13.8 Decisions that remain unresolved

This revision does not finalise:

- Organ-specific diagnostic or deterioration thresholds.
- Baseline periods and worsening criteria.
- Minimum severity or duration.
- Stage 2 prediction horizons.
- Event onset and confirmation rules.
- Competing-event and censoring methodology.
- Final primary and secondary outcomes.
- MIMIC-IV measurement coverage or item mappings.
- Clinical validation or model architecture.

These decisions require further literature review,
methodological assessment and, where appropriate,
clinical review.

---

Version 0.3 status:
CONTROLLED CLARIFICATION — PROVISIONAL.

No clinical labels generated.
No models trained.
No clinical validation performed.
MIMIC-IV implementation pending.

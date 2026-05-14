"""
Comprehensive Medical Reference Ranges Database
Smart Lab Report Analyzer - TM471 Final Year Project
Converted from TypeScript to Python
"""

from dataclasses import dataclass, field
from typing import Optional, Dict, List


@dataclass
class GenderRange:
    low: float
    high: float
    critical_low: Optional[float] = None
    critical_high: Optional[float] = None


@dataclass
class ReferenceRange:
    test_name: str
    abbreviations: List[str]
    unit: str
    low: float
    high: float
    critical_low: Optional[float] = None
    critical_high: Optional[float] = None
    gender_specific: Optional[Dict[str, GenderRange]] = None
    panel: str = ""
    description: str = ""


REFERENCE_RANGES: List[ReferenceRange] = [
    # ==================== CBC PANEL ====================
    ReferenceRange(
        test_name="White Blood Cells",
        abbreviations=["WBC", "WBCs", "Leukocytes", "White Cell Count"],
        unit="/uL", low=4500, high=11000, critical_low=2500, critical_high=30000,
        panel="CBC", description="Measures the total number of white blood cells, which fight infection"
    ),
    ReferenceRange(
        test_name="Red Blood Cells",
        abbreviations=["RBC", "RBCs", "Erythrocytes", "Red Cell Count"],
        unit="million/uL", low=4.1, high=5.9, critical_low=2.0, critical_high=8.0,
        gender_specific={
            "male": GenderRange(low=4.5, high=5.9, critical_low=2.0, critical_high=8.0),
            "female": GenderRange(low=4.1, high=5.1, critical_low=2.0, critical_high=8.0)
        },
        panel="CBC", description="Measures the total number of red blood cells, which carry oxygen"
    ),
    ReferenceRange(
        test_name="Hemoglobin",
        abbreviations=["Hgb", "Hb", "HGB", "Haemoglobin"],
        unit="g/dL", low=12.0, high=17.5, critical_low=7.0, critical_high=20.0,
        gender_specific={
            "male": GenderRange(low=13.5, high=17.5, critical_low=7.0, critical_high=20.0),
            "female": GenderRange(low=12.0, high=16.0, critical_low=7.0, critical_high=20.0)
        },
        panel="CBC", description="Measures the amount of oxygen-carrying protein in the blood"
    ),
    ReferenceRange(
        test_name="Hematocrit",
        abbreviations=["Hct", "HCT", "PCV", "Packed Cell Volume"],
        unit="%", low=36, high=53, critical_low=20, critical_high=60,
        gender_specific={
            "male": GenderRange(low=41, high=53, critical_low=20, critical_high=60),
            "female": GenderRange(low=36, high=46, critical_low=20, critical_high=60)
        },
        panel="CBC", description="Measures the percentage of red blood cells in total blood volume"
    ),
    ReferenceRange(
        test_name="MCV",
        abbreviations=["Mean Corpuscular Volume", "Mean Cell Volume"],
        unit="fL", low=80, high=100, critical_low=60, critical_high=120,
        panel="CBC", description="Measures the average size of red blood cells"
    ),
    ReferenceRange(
        test_name="MCH",
        abbreviations=["Mean Corpuscular Hemoglobin", "Mean Cell Hemoglobin"],
        unit="pg", low=27, high=33,
        panel="CBC", description="Measures the average amount of hemoglobin per red blood cell"
    ),
    ReferenceRange(
        test_name="MCHC",
        abbreviations=["Mean Corpuscular Hemoglobin Concentration", "Mean Cell Hemoglobin Concentration"],
        unit="g/dL", low=32, high=36,
        panel="CBC", description="Measures the average concentration of hemoglobin in red blood cells"
    ),
    ReferenceRange(
        test_name="Platelets",
        abbreviations=["PLT", "Platelet Count", "Thrombocytes"],
        unit="/uL", low=150000, high=400000, critical_low=50000, critical_high=1000000,
        panel="CBC", description="Measures the number of platelets, which help blood clot"
    ),
    ReferenceRange(
        test_name="Neutrophils",
        abbreviations=["Neut", "NEUT", "ANC", "Absolute Neutrophil Count", "Segmented Neutrophils", "Segs"],
        unit="%", low=40, high=70,
        panel="CBC", description="Measures the percentage of neutrophils, the most common type of white blood cell"
    ),
    ReferenceRange(
        test_name="Lymphocytes",
        abbreviations=["Lymph", "LYMPH", "Lymphs"],
        unit="%", low=20, high=40,
        panel="CBC", description="Measures the percentage of lymphocytes, which fight viral infections"
    ),
    ReferenceRange(
        test_name="Monocytes",
        abbreviations=["Mono", "MONO", "Monos"],
        unit="%", low=2, high=8,
        panel="CBC", description="Measures the percentage of monocytes, which fight chronic infections"
    ),
    ReferenceRange(
        test_name="Eosinophils",
        abbreviations=["Eos", "EOS", "Eosin"],
        unit="%", low=1, high=4,
        panel="CBC", description="Measures the percentage of eosinophils, which respond to allergies and parasites"
    ),
    ReferenceRange(
        test_name="Basophils",
        abbreviations=["Baso", "BASO", "Basos"],
        unit="%", low=0.5, high=1,
        panel="CBC", description="Measures the percentage of basophils, involved in inflammatory responses"
    ),

    # ==================== BMP PANEL ====================
    ReferenceRange(
        test_name="Glucose",
        abbreviations=["Gluc", "FBS", "Fasting Blood Sugar", "Blood Sugar", "FBG", "Fasting Glucose"],
        unit="mg/dL", low=70, high=100, critical_low=40, critical_high=500,
        panel="BMP", description="Measures the amount of sugar (glucose) in the blood"
    ),
    ReferenceRange(
        test_name="BUN",
        abbreviations=["Blood Urea Nitrogen", "Urea Nitrogen", "Urea"],
        unit="mg/dL", low=7, high=20,
        panel="BMP", description="Measures the amount of urea nitrogen, a waste product of protein breakdown, in the blood"
    ),
    ReferenceRange(
        test_name="Creatinine",
        abbreviations=["Creat", "Cr", "Serum Creatinine"],
        unit="mg/dL", low=0.6, high=1.2, critical_high=10,
        panel="BMP", description="Measures the level of creatinine, a waste product from muscle activity, in the blood"
    ),
    ReferenceRange(
        test_name="Sodium",
        abbreviations=["Na", "Na+", "Serum Sodium"],
        unit="mEq/L", low=135, high=145, critical_low=120, critical_high=160,
        panel="BMP", description="Measures the level of sodium, an important electrolyte, in the blood"
    ),
    ReferenceRange(
        test_name="Potassium",
        abbreviations=["K", "K+", "Serum Potassium"],
        unit="mEq/L", low=3.5, high=5.0, critical_low=2.5, critical_high=6.5,
        panel="BMP", description="Measures the level of potassium, a critical electrolyte for heart and muscle function"
    ),
    ReferenceRange(
        test_name="Chloride",
        abbreviations=["Cl", "Cl-", "Serum Chloride"],
        unit="mEq/L", low=96, high=106,
        panel="BMP", description="Measures the level of chloride, an electrolyte that helps maintain fluid balance"
    ),
    ReferenceRange(
        test_name="CO2",
        abbreviations=["Carbon Dioxide", "Bicarbonate", "HCO3", "Bicarb", "Total CO2"],
        unit="mEq/L", low=23, high=29,
        panel="BMP", description="Measures the level of carbon dioxide in the blood, indicating acid-base balance"
    ),
    ReferenceRange(
        test_name="Calcium",
        abbreviations=["Ca", "Ca++", "Serum Calcium", "Total Calcium"],
        unit="mg/dL", low=8.5, high=10.5, critical_low=6.0, critical_high=13.0,
        panel="BMP", description="Measures the level of calcium in the blood, important for bones, muscles, and nerves"
    ),

    # ==================== CMP ADDITIONAL ====================
    ReferenceRange(
        test_name="ALT",
        abbreviations=["Alanine Aminotransferase", "SGPT", "Alanine Transaminase", "GPT"],
        unit="U/L", low=7, high=56, critical_high=1000,
        panel="CMP", description="Measures an enzyme found mainly in the liver; elevated levels indicate liver damage"
    ),
    ReferenceRange(
        test_name="AST",
        abbreviations=["Aspartate Aminotransferase", "SGOT", "Aspartate Transaminase", "GOT"],
        unit="U/L", low=10, high=40, critical_high=1000,
        panel="CMP", description="Measures an enzyme found in the liver, heart, and muscles; elevated levels may indicate organ damage"
    ),
    ReferenceRange(
        test_name="ALP",
        abbreviations=["Alkaline Phosphatase", "Alk Phos", "Alk Phosphatase"],
        unit="U/L", low=44, high=147,
        panel="CMP", description="Measures an enzyme found in the liver and bones; helps diagnose liver and bone diseases"
    ),
    ReferenceRange(
        test_name="Albumin",
        abbreviations=["Alb", "Serum Albumin"],
        unit="g/dL", low=3.5, high=5.5,
        panel="CMP", description="Measures the level of albumin, the main protein made by the liver, in the blood"
    ),
    ReferenceRange(
        test_name="Total Protein",
        abbreviations=["TP", "Total Prot", "Serum Protein"],
        unit="g/dL", low=6.0, high=8.3,
        panel="CMP", description="Measures the total amount of protein in the blood, including albumin and globulin"
    ),
    ReferenceRange(
        test_name="Total Bilirubin",
        abbreviations=["TBili", "T Bil", "Bilirubin Total", "TBil"],
        unit="mg/dL", low=0.1, high=1.2, critical_high=10,
        panel="CMP", description="Measures the total amount of bilirubin, a byproduct of red blood cell breakdown"
    ),
    ReferenceRange(
        test_name="Direct Bilirubin",
        abbreviations=["DBili", "D Bil", "Bilirubin Direct", "Conjugated Bilirubin", "DBil"],
        unit="mg/dL", low=0.0, high=0.3,
        panel="CMP", description="Measures the amount of direct (conjugated) bilirubin in the blood"
    ),

    # ==================== LIPID PANEL ====================
    ReferenceRange(
        test_name="Total Cholesterol",
        abbreviations=["Chol", "TC", "Cholesterol Total", "Total Chol"],
        unit="mg/dL", low=0, high=200, critical_high=300,
        panel="Lipid", description="Measures the total amount of cholesterol in the blood; levels below 200 are desirable"
    ),
    ReferenceRange(
        test_name="HDL Cholesterol",
        abbreviations=["HDL", "HDL-C", "Good Cholesterol", "HDL Chol"],
        unit="mg/dL", low=40, high=100,
        panel="Lipid", description="Measures HDL ('good') cholesterol, which helps remove other cholesterol from the blood"
    ),
    ReferenceRange(
        test_name="LDL Cholesterol",
        abbreviations=["LDL", "LDL-C", "Bad Cholesterol", "LDL Chol"],
        unit="mg/dL", low=0, high=100, critical_high=300,
        panel="Lipid", description="Measures LDL ('bad') cholesterol, which can build up in arteries and cause heart disease"
    ),
    ReferenceRange(
        test_name="Triglycerides",
        abbreviations=["TG", "Trig", "Trigs", "TRIG"],
        unit="mg/dL", low=0, high=150, critical_high=500,
        panel="Lipid", description="Measures the amount of triglycerides, a type of fat, in the blood"
    ),

    # ==================== THYROID PANEL ====================
    ReferenceRange(
        test_name="TSH",
        abbreviations=["Thyroid Stimulating Hormone", "Thyrotropin"],
        unit="mIU/L", low=0.4, high=4.0, critical_low=0.1, critical_high=10,
        panel="Thyroid", description="Measures thyroid-stimulating hormone, which controls thyroid gland function"
    ),
    ReferenceRange(
        test_name="Free T4",
        abbreviations=["FT4", "Free Thyroxine", "Free T4 Thyroxine", "Thyroxine Free"],
        unit="ng/dL", low=0.8, high=1.8,
        panel="Thyroid", description="Measures the level of free thyroxine, the active form of thyroid hormone"
    ),
    ReferenceRange(
        test_name="Free T3",
        abbreviations=["FT3", "Free Triiodothyronine", "Free T3 Triiodothyronine", "Triiodothyronine Free"],
        unit="pg/mL", low=2.3, high=4.2,
        panel="Thyroid", description="Measures the level of free triiodothyronine, an active thyroid hormone"
    ),

    # ==================== HbA1c ====================
    ReferenceRange(
        test_name="HbA1c",
        abbreviations=["Glycated Hemoglobin", "Glycosylated Hemoglobin", "A1c", "Hemoglobin A1c"],
        unit="%", low=4.0, high=5.6, critical_high=14,
        panel="Diabetes", description="Measures average blood sugar control over the past 2-3 months"
    ),

    # ==================== IRON STUDIES ====================
    ReferenceRange(
        test_name="Serum Iron",
        abbreviations=["Fe", "Iron", "Iron Serum", "Ferrum"],
        unit="mcg/dL", low=60, high=170,
        panel="Iron Studies", description="Measures the amount of iron in the blood"
    ),
    ReferenceRange(
        test_name="Ferritin",
        abbreviations=["Ferr", "Serum Ferritin"],
        unit="ng/mL", low=12, high=300, critical_low=5,
        gender_specific={
            "male": GenderRange(low=12, high=300, critical_low=5),
            "female": GenderRange(low=12, high=150, critical_low=5)
        },
        panel="Iron Studies", description="Measures ferritin, a protein that stores iron in the body"
    ),
    ReferenceRange(
        test_name="TIBC",
        abbreviations=["Total Iron Binding Capacity", "Total Iron-Binding Capacity", "Iron Binding Capacity"],
        unit="mcg/dL", low=240, high=450,
        panel="Iron Studies", description="Measures the blood's capacity to bind and transport iron"
    ),

    # ==================== COAGULATION ====================
    ReferenceRange(
        test_name="PT",
        abbreviations=["Prothrombin Time", "Pro Time"],
        unit="seconds", low=11, high=13.5, critical_high=30,
        panel="Coagulation", description="Measures how long it takes for blood to clot; used to evaluate bleeding risk"
    ),
    ReferenceRange(
        test_name="INR",
        abbreviations=["International Normalized Ratio"],
        unit="", low=0.8, high=1.1, critical_high=5,
        panel="Coagulation", description="A standardized measure of blood clotting time; used to monitor blood-thinning medications"
    ),
    ReferenceRange(
        test_name="aPTT",
        abbreviations=["APTT", "PTT", "Activated Partial Thromboplastin Time", "Partial Thromboplastin Time"],
        unit="seconds", low=25, high=35, critical_high=70,
        panel="Coagulation", description="Measures the time for blood to clot through the intrinsic pathway"
    ),

    # ==================== VITAMINS ====================
    ReferenceRange(
        test_name="Vitamin D",
        abbreviations=["25-OH Vitamin D", "25-Hydroxy Vitamin D", "25(OH)D", "Calcifediol"],
        unit="ng/mL", low=30, high=100, critical_low=10,
        panel="Vitamins", description="Measures the level of vitamin D, important for bone health and immune function"
    ),
    ReferenceRange(
        test_name="Vitamin B12",
        abbreviations=["B12", "Cobalamin", "Cyanocobalamin"],
        unit="pg/mL", low=200, high=900, critical_low=100,
        panel="Vitamins", description="Measures the level of vitamin B12, essential for nerve function and blood cell production"
    ),
    ReferenceRange(
        test_name="Folate",
        abbreviations=["Folic Acid", "Vitamin B9", "Fol", "Folate Serum"],
        unit="ng/mL", low=2.7, high=17.0,
        panel="Vitamins", description="Measures the level of folate (vitamin B9), essential for DNA synthesis and cell growth"
    ),

    # ==================== CARDIAC/INFLAMMATORY ====================
    ReferenceRange(
        test_name="CRP",
        abbreviations=["C-Reactive Protein", "C Reactive Protein", "hsCRP", "hs-CRP", "High-Sensitivity CRP"],
        unit="mg/L", low=0, high=10, critical_high=100,
        panel="Cardiac/Inflammatory", description="Measures C-reactive protein, a marker of inflammation in the body"
    ),
    ReferenceRange(
        test_name="ESR",
        abbreviations=["Erythrocyte Sedimentation Rate", "Sed Rate", "Sedimentation Rate"],
        unit="mm/hr", low=0, high=20,
        gender_specific={
            "male": GenderRange(low=0, high=20),
            "female": GenderRange(low=0, high=30)
        },
        panel="Cardiac/Inflammatory", description="Measures how quickly red blood cells settle; a non-specific marker of inflammation"
    ),
    ReferenceRange(
        test_name="Troponin I",
        abbreviations=["TnI", "cTnI", "Cardiac Troponin I", "Troponin"],
        unit="ng/mL", low=0, high=0.04, critical_high=0.4,
        panel="Cardiac/Inflammatory", description="Measures troponin I, a protein released when heart muscle is damaged"
    ),
]

# Build abbreviation lookup map
ABBREVIATION_MAP: Dict[str, str] = {}
for ref in REFERENCE_RANGES:
    ABBREVIATION_MAP[ref.test_name.lower()] = ref.test_name
    for abbr in ref.abbreviations:
        ABBREVIATION_MAP[abbr.lower()] = ref.test_name


def find_reference_range(test_name: str, gender: Optional[str] = None) -> Optional[ReferenceRange]:
    """
    Find reference range for a test name or abbreviation.

    This intentionally prefers *precision* over overly-permissive fuzzy matching to prevent
    mismapped labels (e.g., Vitamin D incorrectly resolving to another test).
    """
    del gender  # kept for backward-compatible signature
    normalized = test_name.strip().lower()
    if not normalized:
        return None

    # Direct lookup (exact keys only)
    matched_name = ABBREVIATION_MAP.get(normalized)
    if matched_name:
        for ref in REFERENCE_RANGES:
            if ref.test_name == matched_name:
                return ref

    # Light normalization for common punctuation/spaces
    compact = "".join(ch for ch in normalized if ch.isalnum() or ch.isspace()).strip()
    compact = " ".join(compact.split())

    def tokens(s: str) -> List[str]:
        return [t for t in s.split() if len(t) >= 2]

    query_tokens = set(tokens(compact))

    best_ref: Optional[ReferenceRange] = None
    best_score = 0

    for ref in REFERENCE_RANGES:
        name = ref.test_name.lower()
        name_compact = " ".join("".join(ch for ch in name if ch.isalnum() or ch.isspace()).split())

        score = 0

        if compact == name_compact:
            score = 100
        elif compact and (name_compact.startswith(compact) or compact.startswith(name_compact)):
            # Avoid one-letter/too-short matches (single letters are extremely ambiguous)
            if len(compact) >= 3:
                score = 70

        # Abbreviations: exact match only (prevents "d" matching many unrelated tests)
        for abbr in ref.abbreviations:
            ab = abbr.lower().strip()
            ab_compact = " ".join("".join(ch for ch in ab if ch.isalnum() or ch.isspace()).split())
            if compact == ab_compact:
                score = max(score, 90)

        # Token overlap as tie-breaker for multi-word names
        if query_tokens:
            ref_tokens = set(tokens(name_compact))
            overlap = len(query_tokens & ref_tokens)
            if overlap:
                score = max(score, overlap * 10)

        if score > best_score:
            best_score = score
            best_ref = ref

    # Require a minimum confidence to return a mapping.
    if best_score >= 20:
        return best_ref
    return None


def get_effective_range(ref: ReferenceRange, gender: Optional[str] = None) -> Dict[str, Optional[float]]:
    """Get effective reference range considering gender."""
    if ref.gender_specific and gender and gender in ref.gender_specific:
        gr = ref.gender_specific[gender]
        return {
            "low": gr.low,
            "high": gr.high,
            "critical_low": gr.critical_low if gr.critical_low is not None else ref.critical_low,
            "critical_high": gr.critical_high if gr.critical_high is not None else ref.critical_high,
        }
    return {
        "low": ref.low,
        "high": ref.high,
        "critical_low": ref.critical_low,
        "critical_high": ref.critical_high,
    }


def get_panels() -> Dict[str, List[str]]:
    """Get all panels and their tests."""
    panels = {}
    for ref in REFERENCE_RANGES:
        if ref.panel not in panels:
            panels[ref.panel] = []
        panels[ref.panel].append(ref.test_name)
    return panels


def get_all_tests() -> List[Dict]:
    """Get all tests with their reference ranges."""
    tests = []
    for ref in REFERENCE_RANGES:
        tests.append({
            "name": ref.test_name,
            "abbreviations": ref.abbreviations,
            "unit": ref.unit,
            "low": ref.low,
            "high": ref.high,
            "panel": ref.panel,
            "description": ref.description,
        })
    return tests

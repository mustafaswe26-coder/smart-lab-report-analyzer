"""
Smart Lab Report Analyzer - Flask Web Application
TM471 Final Year Project
Runs on Python + Flask with HTML/CSS/JavaScript frontend
"""

import os
import sys
import json
import uuid
from datetime import datetime

# Auto-include bundled libraries directory
_app_dir = os.path.dirname(os.path.abspath(__file__))
_libs_dir = os.path.join(_app_dir, 'libs')
if os.path.isdir(_libs_dir) and _libs_dir not in sys.path:
    sys.path.insert(0, _libs_dir)

from flask import Flask, render_template, request, jsonify, session, send_file
from werkzeug.utils import secure_filename

from modules.reference_ranges import get_panels, get_all_tests, find_reference_range, get_effective_range
from modules.text_parser import parse_lab_report_text
from modules.classification_engine import classify_result, determine_overall_status, get_status_color, get_status_bg_color, get_status_icon
from modules.explanation_generator import generate_explanation

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')

# In-memory storage for reports (in production, use a database)
reports_db = {}

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page - Landing page with overview."""
    return render_template('index.html')


@app.route('/analyze')
def analyze_page():
    """Analysis page - Upload or paste lab report."""
    return render_template('analyze.html')


@app.route('/results/<report_id>')
def results_page(report_id):
    """Results page - Display analysis results."""
    report = reports_db.get(report_id)
    if not report:
        return render_template('index.html', error="Report not found")
    return render_template('results.html', report=report, report_id=report_id)


@app.route('/history')
def history_page():
    """History page - View past reports."""
    return render_template('history.html', reports=list(reports_db.values()))


@app.route('/reference')
def reference_page():
    """Reference page - Browse all test panels and ranges."""
    panels = get_panels()
    all_tests = get_all_tests()
    return render_template('reference.html', panels=panels, all_tests=all_tests)


@app.route('/about')
def about_page():
    """About page - Project information and methodology."""
    return render_template('about.html')


# ==================== API ROUTES ====================

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """Analyze lab report text and return classification results."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400

        raw_text = data.get('text', '').strip()
        gender = data.get('gender', None)
        patient_name = data.get('patient_name', 'Unknown')
        report_date = data.get('report_date', datetime.now().strftime('%Y-%m-%d'))

        if not raw_text:
            return jsonify({"error": "No lab report text provided"}), 400

        # Step 1: Parse the text
        parsed_results = parse_lab_report_text(raw_text)

        if not parsed_results:
            return jsonify({"error": "Could not parse any test results from the provided text. Please check the format."}), 400

        # Step 2: Classify each result
        classified_results = []
        for parsed in parsed_results:
            try:
                raw_value = float(parsed['value'])
            except (ValueError, TypeError):
                continue

            parsed_unit = parsed.get('unit')
            classification = classify_result(
                parsed['test_name'], raw_value, gender, parsed_unit
            )

            if classification:
                assessed_value = classification.normalized_value

                # Step 3: Generate explanation
                explanation = generate_explanation(
                    test_name=parsed['test_name'],
                    value=assessed_value,
                    status=classification.status,
                    unit=classification.unit or parsed_unit,
                    reference_low=classification.reference_range.get('low'),
                    reference_high=classification.reference_range.get('high'),
                    gender=gender
                )

                result = {
                    "test_name": parsed['test_name'],
                    "matched_test_name": classification.matched_test_name,
                    "value": assessed_value,
                    "unit": classification.unit or parsed_unit or '',
                    "status": classification.status,
                    "is_borderline": classification.is_borderline,
                    "reference_range": classification.reference_range,
                    "critical_range": classification.critical_range,
                    "color": get_status_color(classification.status),
                    "bg_color": get_status_bg_color(classification.status),
                    "icon": get_status_icon(classification.status),
                    "explanation": explanation,
                }
                classified_results.append(result)

        # Step 4: Determine overall status
        overall_status = determine_overall_status(classified_results)

        # Step 5: Calculate summary statistics
        summary = {
            "total_tests": len(classified_results),
            "normal_count": sum(1 for r in classified_results if r['status'] == 'NORMAL'),
            "borderline_count": 0,  # deprecated: retained for template compatibility
            "abnormal_count": sum(1 for r in classified_results if r['status'] in ('LOW', 'HIGH')),
            "critical_count": sum(1 for r in classified_results if r['status'] in ('CRITICAL_LOW', 'CRITICAL_HIGH')),
            "invalid_count": sum(1 for r in classified_results if r['status'] == 'INVALID'),
        }

        # Group results by panel
        panels_found = {}
        for r in classified_results:
            ref = find_reference_range(r['test_name'])
            panel = ref.panel if ref else 'Other'
            if panel not in panels_found:
                panels_found[panel] = []
            panels_found[panel].append(r)

        # Generate report
        report_id = str(uuid.uuid4())[:8]
        report = {
            "id": report_id,
            "patient_name": patient_name,
            "report_date": report_date,
            "analysis_date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "gender": gender or 'Not specified',
            "raw_text": raw_text[:500],  # Store first 500 chars
            "results": classified_results,
            "overall_status": overall_status,
            "summary": summary,
            "panels": panels_found,
        }

        # Store report
        reports_db[report_id] = report

        return jsonify({
            "success": True,
            "report_id": report_id,
            "results": classified_results,
            "overall_status": overall_status,
            "summary": summary,
            "panels": {k: [{"test_name": r["test_name"], "status": r["status"], "value": r["value"], "unit": r["unit"]} for r in v] for k, v in panels_found.items()},
        })

    except Exception as e:
        return jsonify({"error": f"Analysis failed: {str(e)}"}), 500


@app.route('/api/panels')
def api_panels():
    """Get all test panels and their tests."""
    panels = get_panels()
    all_tests = get_all_tests()
    return jsonify({"panels": panels, "tests": all_tests})


@app.route('/api/report/<report_id>')
def api_get_report(report_id):
    """Get a specific report."""
    report = reports_db.get(report_id)
    if not report:
        return jsonify({"error": "Report not found"}), 404
    return jsonify(report)


@app.route('/api/reports')
def api_get_reports():
    """Get all reports."""
    return jsonify(list(reports_db.values()))


@app.route('/api/sample', methods=['POST'])
def api_sample():
    """Generate sample lab report text for testing."""
    sample_reports = {
        "cbc": """Complete Blood Count (CBC)
White Blood Cells (WBC): 12500 /uL [4500-11000]
Red Blood Cells (RBC): 4.2 million/uL [4.1-5.9]
Hemoglobin (Hgb): 11.5 g/dL [12.0-17.5]
Hematocrit (Hct): 35 % [36-53]
MCV: 78 fL [80-100]
MCH: 26 pg [27-33]
MCHC: 33 g/dL [32-36]
Platelets: 180000 /uL [150000-400000]
Neutrophils: 75 % [40-70]
Lymphocytes: 18 % [20-40]
Monocytes: 5 % [2-8]""",

        "cmp": """Comprehensive Metabolic Panel
Glucose: 145 mg/dL [70-100]
BUN: 25 mg/dL [7-20]
Creatinine: 1.5 mg/dL [0.6-1.2]
Sodium: 138 mEq/L [135-145]
Potassium: 4.2 mEq/L [3.5-5.0]
Chloride: 102 mEq/L [96-106]
CO2: 26 mEq/L [23-29]
Calcium: 9.2 mg/dL [8.5-10.5]
ALT: 85 U/L [7-56]
AST: 62 U/L [10-40]
ALP: 120 U/L [44-147]
Albumin: 3.8 g/dL [3.5-5.5]
Total Protein: 7.2 g/dL [6.0-8.3]
Total Bilirubin: 1.8 mg/dL [0.1-1.2]""",

        "lipid": """Lipid Panel
Total Cholesterol: 245 mg/dL [0-200]
HDL Cholesterol: 35 mg/dL [40-100]
LDL Cholesterol: 165 mg/dL [0-100]
Triglycerides: 225 mg/dL [0-150]""",

        "thyroid": """Thyroid Panel
TSH: 8.5 mIU/L [0.4-4.0]
Free T4: 0.6 ng/dL [0.8-1.8]
Free T3: 2.0 pg/mL [2.3-4.2]""",

        "diabetes": """Diabetes Panel
Glucose: 180 mg/dL [70-100]
HbA1c: 8.2 % [4.0-5.6]""",

        "full": """Complete Lab Report - Annual Checkup
Patient: John Doe
Date: 2024-01-15

CBC Panel:
WBC: 12500 /uL [4500-11000]
RBC: 4.2 million/uL [4.1-5.9]
Hemoglobin: 11.5 g/dL [12.0-17.5]
Hematocrit: 35 % [36-53]
MCV: 78 fL [80-100]
Platelets: 180000 /uL [150000-400000]

Metabolic Panel:
Glucose: 145 mg/dL [70-100]
BUN: 25 mg/dL [7-20]
Creatinine: 1.5 mg/dL [0.6-1.2]
Sodium: 138 mEq/L [135-145]
Potassium: 4.2 mEq/L [3.5-5.0]

Lipid Panel:
Total Cholesterol: 245 mg/dL [0-200]
HDL: 35 mg/dL [40-100]
LDL: 165 mg/dL [0-100]
Triglycerides: 225 mg/dL [0-150]

Thyroid:
TSH: 8.5 mIU/L [0.4-4.0]
Free T4: 0.6 ng/dL [0.8-1.8]""",
    }

    return jsonify(sample_reports)


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def page_not_found(e):
    return render_template('index.html', error="Page not found"), 404


@app.errorhandler(500)
def internal_error(e):
    return render_template('index.html', error="Internal server error"), 500


# ==================== MAIN ====================

if __name__ == '__main__':
    print("=" * 60)
    print("  Smart Lab Report Analyzer - TM471 Project")
    print("  Starting server on http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)

# Smart Lab Report Analyzer - TM471 Final Year Project

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation & Running

```bash
# Step 1: Install dependencies
pip install -r requirements.txt

# Step 2: Run the application
python app.py

# Step 3: Open your browser
# Navigate to: http://localhost:5000
```

## 📋 Features

- **40+ Medical Tests** across 11 test panels
- **5-Level Severity Classification**: NORMAL, BORDERLINE, LOW/HIGH, CRITICAL
- **Gender-Specific Ranges** for applicable tests
- **Patient-Friendly Explanations** for every abnormal result
- **Multiple Input Formats** supported (colon, space, pipe, tabular)
- **Sample Reports** for testing (CBC, CMP, Lipid, Thyroid, Diabetes, Full Report)
- **Report History** with persistent storage
- **Reference Range Browser** with search functionality
- **100% Offline** - No internet required after installation
- **Privacy** - All data stays on your machine

## 🏗️ Project Structure

```
MUSTAFA/
├── app.py                    # Flask web application (main entry point)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── modules/                  # Core analysis modules
│   ├── __init__.py           # Package initialization
│   ├── reference_ranges.py   # Medical reference ranges database (40+ tests)
│   ├── classification_engine.py  # 5-level severity classification
│   ├── text_parser.py        # NLP text parsing engine
│   └── explanation_generator.py  # Patient-friendly explanations
├── templates/                # HTML templates
│   ├── base.html             # Base template with nav/footer
│   ├── index.html            # Home/landing page
│   ├── analyze.html          # Analysis page (input & results)
│   ├── results.html          # Detailed results view
│   ├── history.html          # Report history
│   ├── reference.html        # Reference ranges browser
│   └── about.html            # Project information
├── static/                   # Static assets
│   ├── css/
│   │   └── style.css         # Complete stylesheet
│   ├── js/
│   │   └── main.js           # Client-side JavaScript
│   └── img/                  # Images directory
└── uploads/                  # File uploads (if needed)
```

## 🔬 Supported Test Panels

| Panel | Tests | Description |
|-------|-------|-------------|
| CBC | 13 tests | Complete Blood Count |
| BMP | 8 tests | Basic Metabolic Panel |
| CMP | 7 tests | Comprehensive Metabolic Panel |
| Lipid | 4 tests | Lipid/Cholesterol Panel |
| Thyroid | 3 tests | Thyroid Function |
| Diabetes | 1 test | HbA1c Monitoring |
| Iron Studies | 3 tests | Iron Panel |
| Coagulation | 3 tests | Clotting Studies |
| Vitamins | 3 tests | Vitamin D, B12, Folate |
| Cardiac/Inflammatory | 3 tests | CRP, ESR, Troponin |

## ⚕️ Medical Disclaimer

This tool is for **educational and informational purposes only**. It does not provide medical advice, diagnosis, or treatment. Always consult with a qualified healthcare provider for proper interpretation of laboratory results.

## 🛡️ Technology Stack

- **Backend**: Python 3 + Flask
- **Frontend**: HTML5 + CSS3 + JavaScript
- **Classification**: Rule-based Python engine
- **Parsing**: Multi-strategy regex NLP
- **Design**: Responsive, mobile-first UI

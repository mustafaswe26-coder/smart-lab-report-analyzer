"""
Explanation Generator - Smart Lab Report Analyzer
Generates patient-friendly explanations for test results
"""

from typing import Dict, List, Optional

from .reference_ranges import find_reference_range, get_effective_range


EXPLANATION_DATA = {
    "White Blood Cells": {
        "what_it_measures": "White blood cells (WBCs) are part of your immune system and help fight infections.",
        "low_causes": ["Viral infections", "Autoimmune disorders", "Bone marrow problems", "Certain medications", "Radiation therapy"],
        "high_causes": ["Bacterial infections", "Inflammation", "Leukemia", "Stress", "Tissue damage", "Medications like corticosteroids"],
        "low_actions": ["Practice good hygiene to avoid infections", "Report any signs of infection (fever, sore throat) to your doctor", "Discuss medication side effects with your doctor"],
        "high_actions": ["Your doctor may investigate the cause of elevated WBCs", "Monitor for signs of infection or inflammation", "Further testing may be needed to identify the cause"]
    },
    "Red Blood Cells": {
        "what_it_measures": "Red blood cells (RBCs) carry oxygen from your lungs to the rest of your body.",
        "low_causes": ["Anemia", "Iron deficiency", "Vitamin B12 deficiency", "Chronic kidney disease", "Blood loss", "Bone marrow failure"],
        "high_causes": ["Dehydration", "Polycythemia vera", "Lung disease", "High altitude", "Smoking", "Heart disease"],
        "low_actions": ["Eat iron-rich foods (red meat, spinach, beans)", "Consider vitamin B12 and folate supplementation", "Stay hydrated"],
        "high_actions": ["Stay well hydrated", "Avoid smoking", "Your doctor may order additional tests to determine the cause"]
    },
    "Hemoglobin": {
        "what_it_measures": "Hemoglobin is the protein in red blood cells that carries oxygen throughout your body.",
        "low_causes": ["Iron deficiency anemia", "Vitamin deficiency anemia", "Chronic disease", "Blood loss", "Kidney disease", "Bone marrow problems"],
        "high_causes": ["Dehydration", "Polycythemia vera", "Lung disease", "High altitude living", "Smoking", "Heart disease"],
        "low_actions": ["Increase iron-rich foods in your diet (lean meat, beans, dark leafy greens)", "Consider vitamin C to improve iron absorption", "Discuss iron supplements with your doctor"],
        "high_actions": ["Stay well hydrated", "Avoid smoking", "Your doctor may investigate the underlying cause"]
    },
    "Hematocrit": {
        "what_it_measures": "Hematocrit measures the percentage of your blood that is made up of red blood cells.",
        "low_causes": ["Anemia", "Blood loss", "Overhydration", "Nutritional deficiencies", "Bone marrow failure"],
        "high_causes": ["Dehydration", "Polycythemia vera", "Lung disease", "High altitude", "Smoking"],
        "low_actions": ["Eat a balanced diet rich in iron and vitamins", "Stay hydrated appropriately", "Follow up with your doctor for further evaluation"],
        "high_actions": ["Ensure adequate fluid intake", "Avoid smoking", "Discuss results with your doctor"]
    },
    "MCV": {
        "what_it_measures": "MCV (Mean Corpuscular Volume) measures the average size of your red blood cells.",
        "low_causes": ["Iron deficiency anemia", "Thalassemia", "Chronic disease anemia"],
        "high_causes": ["Vitamin B12 deficiency", "Folate deficiency", "Liver disease", "Hypothyroidism", "Alcohol use"],
        "low_actions": ["Consider iron supplementation after consulting your doctor", "Eat iron-rich foods"],
        "high_actions": ["Consider B12 and folate supplementation", "Reduce alcohol consumption", "Discuss with your doctor"]
    },
    "MCH": {
        "what_it_measures": "MCH (Mean Corpuscular Hemoglobin) measures the average amount of hemoglobin in each red blood cell.",
        "low_causes": ["Iron deficiency anemia", "Thalassemia"],
        "high_causes": ["Vitamin B12 deficiency", "Folate deficiency", "Macrocytic anemia"],
        "low_actions": ["Consider iron supplementation after consulting your doctor", "Eat iron-rich foods"],
        "high_actions": ["Discuss vitamin B12 and folate levels with your doctor", "Consider supplementation"]
    },
    "MCHC": {
        "what_it_measures": "MCHC (Mean Corpuscular Hemoglobin Concentration) measures the concentration of hemoglobin in your red blood cells.",
        "low_causes": ["Iron deficiency anemia", "Thalassemia"],
        "high_causes": ["Hereditary spherocytosis", "Autoimmune hemolytic anemia"],
        "low_actions": ["Discuss iron supplementation with your doctor", "Eat iron-rich foods"],
        "high_actions": ["Your doctor may recommend additional tests", "Follow up for further evaluation"]
    },
    "Platelets": {
        "what_it_measures": "Platelets are cells that help your blood clot when you have an injury.",
        "low_causes": ["Viral infections", "Autoimmune disorders (ITP)", "Medication side effects", "Bone marrow problems", "Spleen enlargement"],
        "high_causes": ["Infection or inflammation", "Iron deficiency", "Bone marrow disorders", "After spleen removal", "Reactive thrombocytosis"],
        "low_actions": ["Avoid activities that could cause injury or bleeding", "Report any unusual bruising or bleeding to your doctor immediately", "Avoid aspirin and ibuprofen unless directed by your doctor"],
        "high_actions": ["Stay hydrated", "Your doctor may recommend further testing", "Report any symptoms of blood clots"]
    },
    "Glucose": {
        "what_it_measures": "Glucose (blood sugar) is the main source of energy for your body's cells.",
        "low_causes": ["Skipping meals", "Excessive insulin or diabetes medication", "Intense exercise", "Liver disease", "Alcohol consumption"],
        "high_causes": ["Diabetes mellitus", "Prediabetes", "Stress", "Certain medications (steroids)", "Pancreatic disease", "Lack of physical activity"],
        "low_actions": ["Eat regular, balanced meals", "Keep fast-acting sugar (glucose tablets, juice) available", "If diabetic, review medication with your doctor"],
        "high_actions": ["Reduce sugar and refined carbohydrate intake", "Exercise regularly (with doctor's approval)", "If diabetic, follow your treatment plan carefully", "Monitor blood sugar levels regularly"]
    },
    "BUN": {
        "what_it_measures": "BUN (Blood Urea Nitrogen) measures the amount of urea nitrogen, a waste product from protein breakdown, in your blood.",
        "low_causes": ["Liver disease", "Malnutrition", "Overhydration", "Low protein diet"],
        "high_causes": ["Kidney disease", "Dehydration", "High protein diet", "Heart failure", "Urinary tract obstruction", "Gastrointestinal bleeding"],
        "low_actions": ["Ensure adequate protein intake", "Stay properly hydrated"],
        "high_actions": ["Stay well hydrated", "Reduce excessive protein intake", "Your doctor may evaluate kidney function further"]
    },
    "Creatinine": {
        "what_it_measures": "Creatinine is a waste product from normal muscle breakdown, filtered out by your kidneys.",
        "low_causes": ["Low muscle mass", "Pregnancy", "Malnutrition"],
        "high_causes": ["Kidney disease or damage", "Dehydration", "High muscle mass", "Certain medications", "Urinary tract obstruction"],
        "low_actions": ["Usually not concerning unless accompanied by other symptoms", "Maintain a balanced diet"],
        "high_actions": ["Discuss kidney function with your doctor", "Stay hydrated", "Avoid nephrotoxic medications", "Your doctor may order additional kidney tests"]
    },
    "Sodium": {
        "what_it_measures": "Sodium is an essential electrolyte that helps regulate water balance and nerve/muscle function.",
        "low_causes": ["Excessive water intake", "Heart failure", "Liver disease", "Kidney problems", "Certain medications (diuretics)", "SIADH"],
        "high_causes": ["Dehydration", "Excessive salt intake", "Diabetes insipidus", "Kidney disease", "Cushing's syndrome"],
        "low_actions": ["Follow your doctor's fluid restriction recommendations", "Avoid excessive water intake", "Report symptoms like confusion, nausea, or seizures"],
        "high_actions": ["Stay properly hydrated", "Reduce salt intake", "Report symptoms like excessive thirst, confusion, or lethargy"]
    },
    "Potassium": {
        "what_it_measures": "Potassium is a critical electrolyte for heart function, muscle contractions, and nerve signaling.",
        "low_causes": ["Diuretic use", "Vomiting or diarrhea", "Low dietary potassium", "Certain medications", "Kidney disease"],
        "high_causes": ["Kidney disease", "Medications (ACE inhibitors, potassium-sparing diuretics)", "Tissue damage", "Addison's disease", "Excessive potassium intake"],
        "low_actions": ["Eat potassium-rich foods (bananas, oranges, potatoes)", "Take potassium supplements only as prescribed", "Report muscle weakness or irregular heartbeat"],
        "high_actions": ["Limit high-potassium foods", "Seek immediate medical attention for heart palpitations", "Review medications with your doctor"]
    },
    "Chloride": {
        "what_it_measures": "Chloride is an electrolyte that works with sodium to maintain fluid balance and acid-base levels.",
        "low_causes": ["Vomiting", "Diuretic use", "Metabolic alkalosis", "Kidney problems"],
        "high_causes": ["Dehydration", "Kidney disease", "Metabolic acidosis", "High sodium intake"],
        "low_actions": ["Stay properly hydrated", "Follow your doctor's dietary recommendations"],
        "high_actions": ["Stay hydrated", "Reduce salt intake", "Discuss with your doctor"]
    },
    "CO2": {
        "what_it_measures": "CO2 (bicarbonate) helps maintain the acid-base balance (pH) in your blood.",
        "low_causes": ["Metabolic acidosis", "Kidney disease", "Diabetic ketoacidosis", "Diarrhea"],
        "high_causes": ["Metabolic alkalosis", "Vomiting", "Diuretic use", "Lung disease"],
        "low_actions": ["Discuss with your doctor for further evaluation", "Report any breathing difficulties"],
        "high_actions": ["Follow up with your doctor", "Report any confusion or breathing changes"]
    },
    "Calcium": {
        "what_it_measures": "Calcium is essential for strong bones, teeth, nerve function, and muscle contraction.",
        "low_causes": ["Vitamin D deficiency", "Hypoparathyroidism", "Kidney disease", "Low albumin", "Magnesium deficiency", "Pancreatitis"],
        "high_causes": ["Hyperparathyroidism", "Cancer", "Excess vitamin D", "Certain medications", "Dehydration", "Bone disease"],
        "low_actions": ["Increase calcium-rich foods (dairy, leafy greens)", "Consider vitamin D supplementation", "Discuss calcium supplements with your doctor"],
        "high_actions": ["Stay well hydrated", "Reduce excessive calcium intake", "Your doctor will investigate the cause"]
    },
    "ALT": {
        "what_it_measures": "ALT (Alanine Aminotransferase) is an enzyme found mainly in the liver. High levels suggest liver damage.",
        "low_causes": ["Usually not clinically significant", "Vitamin B6 deficiency"],
        "high_causes": ["Hepatitis", "Fatty liver disease", "Alcohol abuse", "Medication side effects", "Liver cirrhosis", "Mononucleosis"],
        "low_actions": ["No specific action usually needed for low ALT"],
        "high_actions": ["Avoid alcohol", "Review medications with your doctor for liver effects", "Your doctor may order additional liver tests", "Maintain a healthy weight"]
    },
    "AST": {
        "what_it_measures": "AST (Aspartate Aminotransferase) is an enzyme found in the liver, heart, and muscles. High levels may indicate organ damage.",
        "low_causes": ["Usually not clinically significant", "Vitamin B6 deficiency"],
        "high_causes": ["Liver disease", "Heart attack", "Muscle injury", "Hepatitis", "Alcohol abuse", "Pancreatitis"],
        "low_actions": ["No specific action usually needed for low AST"],
        "high_actions": ["Your doctor will investigate the cause based on other tests", "Avoid alcohol", "Report any chest pain or muscle pain to your doctor"]
    },
    "ALP": {
        "what_it_measures": "ALP (Alkaline Phosphatase) is an enzyme found mainly in the liver and bones.",
        "low_causes": ["Malnutrition", "Zinc deficiency", "Hypothyroidism", "Celiac disease"],
        "high_causes": ["Liver disease", "Bone disorders", "Vitamin D deficiency", "Hyperparathyroidism", "Pregnancy (normal)"],
        "low_actions": ["Ensure adequate nutrition", "Discuss with your doctor"],
        "high_actions": ["Your doctor may order additional liver or bone tests", "Discuss the results with your healthcare provider"]
    },
    "Albumin": {
        "what_it_measures": "Albumin is the main protein made by your liver. It helps maintain blood volume and transport substances.",
        "low_causes": ["Liver disease", "Kidney disease", "Malnutrition", "Inflammation", "Gut absorption problems"],
        "high_causes": ["Dehydration", "High protein diet"],
        "low_actions": ["Ensure adequate protein intake", "Discuss liver and kidney function with your doctor", "Your doctor may investigate the cause further"],
        "high_actions": ["Stay well hydrated", "Usually not concerning if other tests are normal"]
    },
    "Total Protein": {
        "what_it_measures": "Total protein measures the total amount of protein in your blood, including albumin and globulins.",
        "low_causes": ["Liver disease", "Kidney disease", "Malnutrition", "Absorption disorders"],
        "high_causes": ["Chronic inflammation", "Multiple myeloma", "Dehydration", "Autoimmune diseases"],
        "low_actions": ["Ensure adequate dietary protein", "Discuss with your doctor for further evaluation"],
        "high_actions": ["Stay hydrated", "Your doctor may order additional tests to identify the cause"]
    },
    "Total Bilirubin": {
        "what_it_measures": "Bilirubin is a yellowish substance produced when red blood cells break down. The liver processes it for removal.",
        "low_causes": ["Usually not clinically significant", "Increased red blood cell breakdown"],
        "high_causes": ["Liver disease", "Bile duct obstruction", "Hepatitis", "Gilbert's syndrome", "Hemolytic anemia"],
        "low_actions": ["No specific action needed for low bilirubin"],
        "high_actions": ["Your doctor will investigate the cause", "Report any yellowing of skin or eyes (jaundice)", "Avoid alcohol", "Discuss further liver testing with your doctor"]
    },
    "Direct Bilirubin": {
        "what_it_measures": "Direct (conjugated) bilirubin is the form processed by the liver. Elevated levels may indicate liver or bile duct problems.",
        "low_causes": ["Usually not clinically significant"],
        "high_causes": ["Bile duct obstruction", "Liver disease", "Hepatitis", "Gallstones"],
        "low_actions": ["No specific action needed for low direct bilirubin"],
        "high_actions": ["Your doctor may order imaging tests of the liver and bile ducts", "Report any jaundice or abdominal pain"]
    },
    "Total Cholesterol": {
        "what_it_measures": "Total cholesterol measures the overall amount of cholesterol in your blood, including both 'good' and 'bad' types.",
        "low_causes": ["Malnutrition", "Liver disease", "Hyperthyroidism", "Certain medications"],
        "high_causes": ["Poor diet (high in saturated fats)", "Lack of exercise", "Obesity", "Genetics (familial hypercholesterolemia)", "Smoking"],
        "low_actions": ["Usually not a concern unless extremely low", "Maintain a balanced diet"],
        "high_actions": ["Reduce saturated fat and trans fat intake", "Exercise regularly (at least 150 minutes/week)", "Maintain a healthy weight", "Discuss cholesterol management with your doctor"]
    },
    "HDL Cholesterol": {
        "what_it_measures": "HDL ('good') cholesterol helps remove other forms of cholesterol from your bloodstream, protecting against heart disease.",
        "low_causes": ["Lack of exercise", "Smoking", "Obesity", "Poor diet", "Genetics", "Type 2 diabetes"],
        "high_causes": ["Regular aerobic exercise", "Healthy diet", "Moderate alcohol consumption", "Genetics"],
        "low_actions": ["Exercise regularly (aerobic exercise is most effective)", "Quit smoking", "Eat healthy fats (olive oil, nuts, avocados)", "Maintain a healthy weight"],
        "high_actions": ["This is generally good - keep up your healthy lifestyle"]
    },
    "LDL Cholesterol": {
        "what_it_measures": "LDL ('bad') cholesterol can build up in your arteries and increase your risk of heart disease and stroke.",
        "low_causes": ["Usually desirable", "Certain medications", "Malnutrition"],
        "high_causes": ["Diet high in saturated and trans fats", "Lack of exercise", "Obesity", "Genetics", "Smoking", "Diabetes"],
        "low_actions": ["Low LDL is generally desirable and not a concern"],
        "high_actions": ["Reduce saturated fat, trans fat, and dietary cholesterol", "Increase fiber intake (oats, beans, fruits)", "Exercise regularly", "Discuss medication options with your doctor if lifestyle changes aren't enough"]
    },
    "Triglycerides": {
        "what_it_measures": "Triglycerides are a type of fat in your blood. After eating, calories that aren't needed are converted to triglycerides.",
        "low_causes": ["Malnutrition", "Hyperthyroidism", "Certain medications"],
        "high_causes": ["Obesity", "Excessive alcohol consumption", "Uncontrolled diabetes", "High-calorie diet", "Kidney disease", "Certain medications"],
        "low_actions": ["Low triglycerides are generally not concerning"],
        "high_actions": ["Reduce sugar and refined carbohydrate intake", "Limit alcohol consumption", "Exercise regularly", "Maintain a healthy weight", "Control blood sugar if diabetic"]
    },
    "TSH": {
        "what_it_measures": "TSH (Thyroid Stimulating Hormone) controls how your thyroid gland produces hormones that regulate metabolism.",
        "low_causes": ["Hyperthyroidism (overactive thyroid)", "Excess thyroid hormone medication", "Pituitary gland problems"],
        "high_causes": ["Hypothyroidism (underactive thyroid)", "Hashimoto's thyroiditis", "Iodine deficiency", "Certain medications"],
        "low_actions": ["Your doctor may order Free T4 and Free T3 tests", "Report symptoms like rapid heartbeat, weight loss, or anxiety"],
        "high_actions": ["Your doctor may order Free T4 and Free T3 tests", "Report symptoms like fatigue, weight gain, cold sensitivity, or depression", "Thyroid medication may be needed"]
    },
    "Free T4": {
        "what_it_measures": "Free T4 (Free Thyroxine) is the active form of thyroid hormone that regulates your body's metabolism.",
        "low_causes": ["Hypothyroidism", "Hashimoto's thyroiditis", "Iodine deficiency", "Pituitary gland problems"],
        "high_causes": ["Hyperthyroidism", "Graves' disease", "Excess thyroid medication", "Thyroiditis"],
        "low_actions": ["Discuss thyroid hormone replacement therapy with your doctor", "Report fatigue, weight gain, and cold sensitivity"],
        "high_actions": ["Your doctor may adjust or prescribe anti-thyroid medication", "Report rapid heartbeat, weight loss, and anxiety"]
    },
    "Free T3": {
        "what_it_measures": "Free T3 (Free Triiodothyronine) is the most active thyroid hormone, affecting nearly every process in the body.",
        "low_causes": ["Hypothyroidism", "Severe illness", "Malnutrition", "Pituitary problems"],
        "high_causes": ["Hyperthyroidism", "Graves' disease", "T3 thyrotoxicosis", "Thyroid medication"],
        "low_actions": ["Discuss thyroid evaluation with your doctor", "Report symptoms of low thyroid function"],
        "high_actions": ["Your doctor may adjust your thyroid medication", "Report symptoms of overactive thyroid"]
    },
    "HbA1c": {
        "what_it_measures": "HbA1c (Glycated Hemoglobin) shows your average blood sugar level over the past 2-3 months.",
        "low_causes": ["Frequent low blood sugar episodes", "Hemolytic anemia", "Blood loss", "Pregnancy"],
        "high_causes": ["Diabetes mellitus", "Prediabetes", "Poor blood sugar control", "Iron deficiency anemia (may falsely elevate)"],
        "low_actions": ["If diabetic, review your treatment plan with your doctor to avoid low blood sugar"],
        "high_actions": ["Reduce sugar and refined carbohydrate intake", "Exercise regularly", "Follow your diabetes treatment plan", "Monitor blood sugar more frequently", "Schedule regular follow-ups with your doctor"]
    },
    "Serum Iron": {
        "what_it_measures": "Serum iron measures the amount of iron circulating in your blood.",
        "low_causes": ["Iron deficiency", "Chronic blood loss", "Poor dietary iron intake", "Pregnancy", "Malabsorption"],
        "high_causes": ["Iron overload (hemochromatosis)", "Excess iron supplementation", "Hemolytic anemia", "Liver disease"],
        "low_actions": ["Eat iron-rich foods (red meat, beans, spinach)", "Consider iron supplements with your doctor", "Take iron with vitamin C for better absorption"],
        "high_actions": ["Avoid iron supplements unless prescribed", "Reduce iron-rich food intake if recommended", "Your doctor may investigate for hemochromatosis"]
    },
    "Ferritin": {
        "what_it_measures": "Ferritin is a protein that stores iron in your cells. This test shows your body's total iron stores.",
        "low_causes": ["Iron deficiency", "Chronic blood loss", "Inadequate dietary iron", "Pregnancy", "Heavy menstrual periods"],
        "high_causes": ["Iron overload", "Hemochromatosis", "Inflammation", "Liver disease", "Chronic conditions"],
        "low_actions": ["Increase iron-rich foods in your diet", "Discuss iron supplementation with your doctor", "Take with vitamin C for better absorption", "Your doctor may investigate the cause of iron loss"],
        "high_actions": ["Avoid iron supplements", "Reduce vitamin C with meals (which increases iron absorption)", "Your doctor may investigate for iron overload conditions"]
    },
    "TIBC": {
        "what_it_measures": "TIBC (Total Iron Binding Capacity) measures how well your blood can transport iron.",
        "low_causes": ["Iron overload", "Hemochromatosis", "Malnutrition", "Liver disease", "Inflammation"],
        "high_causes": ["Iron deficiency anemia", "Pregnancy", "Oral contraceptives"],
        "low_actions": ["Avoid iron supplements unless prescribed", "Discuss with your doctor"],
        "high_actions": ["This often indicates iron deficiency - discuss iron supplementation with your doctor", "Eat more iron-rich foods"]
    },
    "PT": {
        "what_it_measures": "PT (Prothrombin Time) measures how long it takes your blood to clot. It helps evaluate bleeding risk.",
        "low_causes": ["Usually not clinically significant", "Vitamin K excess", "Thrombophilia"],
        "high_causes": ["Warfarin (blood thinner) use", "Vitamin K deficiency", "Liver disease", "DIC (Disseminated Intravascular Coagulation)", "Bile duct obstruction"],
        "low_actions": ["No specific action usually needed"],
        "high_actions": ["If on blood thinners, discuss dosage with your doctor", "Report any unusual bleeding or bruising", "Your doctor may investigate liver function"]
    },
    "INR": {
        "what_it_measures": "INR (International Normalized Ratio) is a standardized measure of how quickly your blood clots, used to monitor blood-thinning medications.",
        "low_causes": ["Usually indicates blood clots too quickly", "Inadequate blood thinner dose"],
        "high_causes": ["Excessive blood thinner dose", "Liver disease", "Vitamin K deficiency", "Bleeding risk"],
        "low_actions": ["If on blood thinners, your dose may need adjustment - consult your doctor"],
        "high_actions": ["Seek immediate medical attention if INR is very high", "Report any unusual bleeding or bruising", "If on blood thinners, discuss dosage adjustment with your doctor"]
    },
    "aPTT": {
        "what_it_measures": "aPTT (Activated Partial Thromboplastin Time) measures how long it takes your blood to clot through a specific pathway.",
        "low_causes": ["Usually not clinically significant", "Thrombophilia", "Acute phase reaction"],
        "high_causes": ["Heparin use", "Hemophilia", "Von Willebrand disease", "Liver disease", "DIC", "Lupus anticoagulant"],
        "low_actions": ["No specific action usually needed"],
        "high_actions": ["Report any unusual bleeding", "If on heparin, discuss dosage with your doctor", "Your doctor may order additional clotting tests"]
    },
    "Vitamin D": {
        "what_it_measures": "Vitamin D helps your body absorb calcium and is essential for bone health and immune function.",
        "low_causes": ["Lack of sunlight exposure", "Poor dietary intake", "Malabsorption disorders", "Kidney disease", "Liver disease", "Obesity"],
        "high_causes": ["Excessive supplementation", "Granulomatous diseases", "Hyperparathyroidism"],
        "low_actions": ["Get moderate sun exposure (15-20 minutes daily)", "Eat vitamin D-rich foods (fatty fish, fortified milk, eggs)", "Consider vitamin D supplements as recommended by your doctor"],
        "high_actions": ["Reduce vitamin D supplementation", "Discuss calcium levels with your doctor"]
    },
    "Vitamin B12": {
        "what_it_measures": "Vitamin B12 is essential for nerve function, DNA production, and red blood cell formation.",
        "low_causes": ["Pernicious anemia", "Vegetarian/vegan diet", "Malabsorption (celiac, Crohn's)", "Medications (metformin, PPIs)", "Aging"],
        "high_causes": ["Excessive supplementation", "Liver disease", "Kidney disease", "Leukemia"],
        "low_actions": ["Eat B12-rich foods (meat, fish, dairy, eggs)", "Consider B12 supplements or injections", "Discuss malabsorption testing with your doctor"],
        "high_actions": ["Reduce B12 supplementation if taking excess", "Usually not concerning, but discuss with your doctor"]
    },
    "Folate": {
        "what_it_measures": "Folate (Vitamin B9) is essential for DNA synthesis and cell growth, especially important during pregnancy.",
        "low_causes": ["Poor dietary intake", "Malabsorption", "Alcoholism", "Certain medications", "Pregnancy (increased need)"],
        "high_causes": ["Excessive supplementation", "Vitamin B12 deficiency (can mask with high folate)"],
        "low_actions": ["Eat folate-rich foods (leafy greens, citrus, beans)", "Consider folic acid supplements", "If pregnant, ensure adequate folate intake"],
        "high_actions": ["Reduce folate supplements", "Have your B12 levels checked (high folate can mask B12 deficiency)"]
    },
    "CRP": {
        "what_it_measures": "CRP (C-Reactive Protein) is produced by the liver in response to inflammation. It's a general marker of inflammation in the body.",
        "low_causes": ["No significant inflammation present", "Normal healthy state"],
        "high_causes": ["Infection", "Autoimmune diseases", "Chronic inflammation", "Heart disease risk", "Cancer", "Injury"],
        "low_actions": ["Low CRP is a good sign of low inflammation"],
        "high_actions": ["Your doctor will investigate the source of inflammation", "Discuss cardiovascular risk factors with your doctor", "Report any symptoms of infection or autoimmune conditions"]
    },
    "ESR": {
        "what_it_measures": "ESR (Erythrocyte Sedimentation Rate) measures how quickly red blood cells settle, indicating inflammation.",
        "low_causes": ["Usually not clinically significant", "Polycythemia", "Sickle cell disease"],
        "high_causes": ["Infection", "Autoimmune diseases", "Inflammatory conditions", "Cancer", "Anemia", "Pregnancy", "Aging"],
        "low_actions": ["Low ESR is generally a good sign"],
        "high_actions": ["Your doctor will investigate the cause of elevated ESR", "Report any symptoms of infection or inflammation", "Additional tests may be needed"]
    },
    "Troponin I": {
        "what_it_measures": "Troponin I is a protein found in heart muscle. Its presence in blood indicates heart muscle damage.",
        "low_causes": ["Normal - no detectable heart muscle damage"],
        "high_causes": ["Heart attack (myocardial infarction)", "Heart muscle injury", "Myocarditis", "Pulmonary embolism", "Kidney disease"],
        "low_actions": ["This is normal and indicates no detectable heart damage"],
        "high_actions": ["SEEK IMMEDIATE MEDICAL ATTENTION - this may indicate heart damage", "Call emergency services if you have chest pain, shortness of breath, or dizziness", "Do not wait - this is a medical emergency"]
    },
}


def generate_explanation(test_name: str, value: float, status: str, unit: Optional[str] = None,
                         reference_low: Optional[float] = None, reference_high: Optional[float] = None,
                         gender: Optional[str] = None) -> Dict:
    """Generate patient-friendly explanation for a test result."""
    ref = find_reference_range(test_name)
    matched_name = ref.test_name if ref else test_name
    data = EXPLANATION_DATA.get(matched_name)

    if not data:
        return {
            "what_it_measures": f"{test_name} is a laboratory test result from your report.",
            "what_result_means": _get_status_description(status, value, unit, reference_low, reference_high),
            "possible_causes": ["Further investigation may be needed to determine the significance"],
            "what_to_do": ["Discuss this result with your healthcare provider for proper interpretation"],
        }

    is_abnormal = status in ("LOW", "HIGH", "CRITICAL_LOW", "CRITICAL_HIGH", "INVALID")
    is_low = status in ("LOW", "CRITICAL_LOW")

    explanation = {
        "what_it_measures": data["what_it_measures"],
        "what_result_means": _get_status_description(status, value, unit, reference_low, reference_high),
        "possible_causes": data["low_causes" if is_low else "high_causes"] if is_abnormal else [],
        "what_to_do": data["low_actions" if is_low else "high_actions"] if is_abnormal else ["Your result is within the normal range. Continue maintaining a healthy lifestyle."],
    }

    if is_abnormal:
        explanation["what_to_do"].append("IMPORTANT: Consult your doctor for proper evaluation and diagnosis. This is not medical advice.")

    return explanation


def _get_status_description(status: str, value: float, unit: Optional[str] = None,
                            ref_low: Optional[float] = None, ref_high: Optional[float] = None) -> str:
    """Get a human-readable description for the test status."""
    value_str = f"{value}{f' {unit}' if unit else ''}"
    range_str = f" (normal range: {ref_low}-{ref_high}{f' {unit}' if unit else ''})" if ref_low is not None and ref_high is not None else ""

    descriptions = {
        "NORMAL": f"Your result of {value_str} is within the normal range{range_str}. This means the test result is as expected for a healthy individual.",
        "LOW": f"Your result of {value_str} is below the normal range{range_str}. This suggests a lower than expected level that may require medical attention.",
        "HIGH": f"Your result of {value_str} is above the normal range{range_str}. This suggests a higher than expected level that may require medical attention.",
        "CRITICAL_LOW": f"URGENT: Your result of {value_str} is critically low{range_str}. This requires immediate medical attention. Please contact your healthcare provider as soon as possible.",
        "CRITICAL_HIGH": f"URGENT: Your result of {value_str} is critically high{range_str}. This requires immediate medical attention. Please contact your healthcare provider as soon as possible.",
        "INVALID": f"Your result of {value_str} appears unrealistic or inconsistent with the expected scale{range_str}. This may be a reporting or unit-entry issue; please verify the value and unit from the lab report.",
    }
    return descriptions.get(status, f"Your result is {value_str}.")

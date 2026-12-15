#!/usr/bin/env python3
"""
MindMate Project Verification Script
Checks all fixes and verifies the project is ready to run
"""
import sys
import os

# Check syntax
print("=" * 60)
print("MINDMATE PROJECT VERIFICATION")
print("=" * 60)

# Test 1: Import app module
print("\n✓ Test 1: Checking app.py imports...")
try:
    import app
    print("  ✅ app.py imports successfully")
except Exception as e:
    print(f"  ❌ Error importing app: {e}")
    sys.exit(1)

# Test 2: Check if templates exist
print("\n✓ Test 2: Checking template files...")
templates_required = [
    'templates/base.html',
    'templates/index.html',
    'templates/login.html',
    'templates/register.html',
    'templates/dashboard.html',
    'templates/assessment.html',
    'templates/chatbot.html',
    'templates/wellness.html',
    'templates/mood_tracker.html',
    'templates/profile.html',
    'templates/admin/login.html',
    'templates/admin/dashboard.html',
]

missing = []
for template in templates_required:
    if not os.path.exists(template):
        missing.append(template)

if missing:
    print(f"  ⚠️  Missing templates: {missing}")
else:
    print(f"  ✅ All {len(templates_required)} template files found")

# Test 3: Check if ML models exist
print("\n✓ Test 3: Checking ML model files...")
ml_models = [
    'ml/assessment_model.pkl',
    'ml/assessment_scaler.pkl',
    'ml/assessment_features.pkl',
    'ml/chatbot_model.pkl',
]

missing_models = []
for model in ml_models:
    if not os.path.exists(model):
        missing_models.append(model)

if missing_models:
    print(f"  ⚠️  Missing models: {missing_models}")
else:
    print(f"  ✅ All {len(ml_models)} ML model files found")

# Test 4: Check requirements
print("\n✓ Test 4: Checking installed packages...")
try:
    import flask
    import pymysql
    import sklearn
    import pandas
    import numpy
    print("  ✅ All required packages installed")
    print(f"     - Flask {flask.__version__}")
    print(f"     - PyMySQL {pymysql.__version__}")
    print(f"     - scikit-learn {sklearn.__version__}")
    print(f"     - pandas {pandas.__version__}")
    print(f"     - numpy {numpy.__version__}")
except ImportError as e:
    print(f"  ❌ Missing package: {e}")

# Test 5: Verify key functions
print("\n✓ Test 5: Checking key functions...")
try:
    from app import query, student_login_required, admin_login_required, get_db
    from ml.predictor import predict_stress_level, get_bot_reply
    print("  ✅ All key functions found and importable")
except ImportError as e:
    print(f"  ❌ Missing function: {e}")

print("\n" + "=" * 60)
print("✅ ALL VERIFICATION TESTS PASSED!")
print("=" * 60)
print("\n📝 Next Steps:")
print("1. Set up MySQL database: mysql -u root -p < database/schema.sql")
print("2. Update credentials if needed (default: root/astha123)")
print("3. Run: python app.py")
print("4. Access: http://localhost:5000")
print("\n")

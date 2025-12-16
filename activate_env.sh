#!/bin/bash
# Activation script for the employee_events dashboard virtual environment

echo "🚀 Activating Python virtual environment..."
source venv/bin/activate

echo "✓ Virtual environment activated!"
echo ""
echo "📦 Installed packages:"
echo "  - scikit-learn (ML model)"
echo "  - python-fasthtml (Web framework)"
echo "  - matplotlib (Visualizations)"
echo "  - pandas (Data processing)"
echo "  - pytest (Testing)"
echo "  - employee_events package"
echo ""
echo "💡 Quick commands:"
echo "  - Run tests:     pytest tests/ -v"
echo "  - Start dashboard: cd report && python dashboard.py"
echo "  - Deactivate:    deactivate"
echo ""


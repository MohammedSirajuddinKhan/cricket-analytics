"""Quick script to regenerate the modern dashboard"""
from modern_dashboard import ModernDashboard
import logging

# Setup logger
logger = logging.getLogger('Dashboard')
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter('%(message)s'))
logger.addHandler(handler)

# Create dashboard
print("🎨 Regenerating next-gen dashboard with modern features...")
dash = ModernDashboard(logger)
path = dash.create_dashboard()
print(f"✅ Dashboard created successfully: {path}")
print("🚀 Features added:")
print("   ✓ Dark/Light mode toggle")
print("   ✓ Animated statistics counters")
print("   ✓ Player comparison tool")
print("   ✓ Advanced search and filters")
print("   ✓ Smooth animations and transitions")
print("   ✓ Glassmorphism effects")
print("   ✓ Responsive design")
print("\n💡 Run 'python serve_dashboard.py' to view the dashboard!")

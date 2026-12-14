import sys
from pathlib import Path

# Sørger for at 'backend' kan importeres, uanset hvor pytest køres fra.
sys.path.insert(0, str(Path(__file__).parent))

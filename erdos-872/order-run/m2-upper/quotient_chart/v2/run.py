from pathlib import Path
import sys

P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from build import *

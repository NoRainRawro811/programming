"""
This is an example of importing files from parental directories
"""

import sys # Imports sys, a built-in python library.
from pathlib import Path # Imports Path from pathlib, another built-in python library. 

Funsies = Path(__file__).resolve().parents[3] / "Funsies/functioning" # Change .parents[#] to climb more than one, otherwise, remove brackets.
# PS on that one, counting starts at 0 in the .parents[#] thing. so 3 is 4, and so on.
sys.path.append(str(Funsies)) # Adds Funsies/functioning to Python's checklist of places to look.
# ^^^ sys checks in this order: 
# 1. Current folder. 
# 2. Python's libs (sys, pathlib, and math)
# 3. Installed pkgs from pip install 
# 4. Whatever we put in that line.
from funniFunctionsToNeverCall import amHateSpeech # type: ignore 
#^^^ 'type: ignore' takes out mistake lines on that line. The line imports amhatespeech function from funniFunctionsToNeverCall.py.
amHateSpeech() # Calling said function 
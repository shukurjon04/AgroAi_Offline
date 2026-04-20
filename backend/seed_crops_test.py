"""
Test: 1000 ta ekin qo'shish
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import seed_crops_fast modulidan
from seed_crops_fast import seed_crops_fast

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 TEST: 1000 TA EKIN QO'SHISH")
    print("=" * 60)
    
    seed_crops_fast(target_count=1000)
    
    print("\n✅ Test muvaffaqiyatli!")

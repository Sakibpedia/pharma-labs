import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from metstab.app import main
if __name__ == '__main__':
    raise SystemExit(main())

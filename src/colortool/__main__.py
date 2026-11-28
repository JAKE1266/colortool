"""支持 ``python -m colortool`` 直接运行。"""

import sys

from colortool.cli import main

if __name__ == "__main__":
    sys.exit(main())

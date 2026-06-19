#!/usr/bin/env python3
from pathlib import Path
import sys

schema = Path(sys.argv[1]).read_text().strip().split("=", 1)[1]
Path(sys.argv[2]).write_text(f'#define SCHEMA_VERSION "{schema}"\n')

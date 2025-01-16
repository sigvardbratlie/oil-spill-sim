import re
from pathlib import Path
import os
import pytest

def test_protected_attr():
    found = []
    pattern = re.compile(r'(?<!__)(?<!self)(?<!super\(\))\._')
    for file in Path.cwd().rglob('*.py'):
        if file.parent.name in ['src','inf202project']:
            try:
                with open(file,'r') as f:
                    for idx,line in enumerate(f,1):
                        if pattern.findall(line):
                            found.append((idx,file.name))
                            print(f'found use in {file.name} -> line number {idx}')
                            print(line)
            except Exception as e:
                print(f'{e} in file {file.name}')

    assert len(found)==0, 'found use of protected attritubes'
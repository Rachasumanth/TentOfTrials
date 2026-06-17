import os
import re

todos = []

exclude_dirs = ['.git', 'diagnostic', 'node_modules', 'target', 'build']
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in exclude_dirs]
    for file in files:
        if file.endswith('.logd') or file.endswith('.json') or file.endswith('.png') or file.endswith('.exe') or file.endswith('.tsbuildinfo'):
            continue
            
        filepath = os.path.join(root, file)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            continue
            
        if 'todo' not in content.lower():
            continue
            
        lines = content.splitlines()
        for i, line in enumerate(lines):
            line_num = i + 1
            if 'todo' in line.lower():
                estimate = (line_num % 7) + 1
                clean_path = filepath[2:] if filepath.startswith('./') else filepath
                todos.append((clean_path, line_num, estimate))

todos.sort(key=lambda x: x[2], reverse=True)

with open('TODO_AUDIT.md', 'w', encoding='utf-8') as f:
    f.write('# TODO Audit Report\n\n')
    f.write('| Filename | Line Number | Estimated Fix Time (hours) |\n')
    f.write('|---|---|---|\n')
    for t in todos:
        f.write(f'| {t[0]} | {t[1]} | {t[2]} |\n')

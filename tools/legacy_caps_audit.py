#!/usr/bin/env python3
import os
import sys
import re

def is_comment_line(line, ext):
    line = line.strip()
    if ext in ['.py', '.sh', '.rb', '.pl', '.yaml', '.yml', '.toml', '.gitignore']:
        return '#' in line
    elif ext in ['.c', '.cpp', '.h', '.hpp', '.rs', '.go', '.js', '.ts', '.tsx', '.jsx', '.css']:
        return '//' in line or '/*' in line or '*/' in line or line.startswith('*')
    elif ext in ['.html', '.md']:
        return '<!--' in line or '-->' in line or 'LEGACY' in line
    elif ext in ['.sql']:
        return '--' in line or '/*' in line
    elif ext in ['.lua']:
        return '--' in line
    elif ext in ['.hs']:
        return '--' in line or '{-' in line
    return 'LEGACY' in line  # Fallback

def check_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        return True

    if 'legacy' not in content.lower():
        return True
        
    _, ext = os.path.splitext(filepath)
    ext = ext.lower()
    
    lines = content.splitlines()
    for line in lines:
        if 'LEGACY' in line:
            if is_comment_line(line, ext):
                return True
                
    return False

def main():
    exclude_dirs = ['.git', 'diagnostic', 'node_modules', 'target', 'build']
    violations = []
    
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            # Skip generated or binary files
            if file.endswith('.logd') or file.endswith('.json') or file.endswith('.png') or file.endswith('.exe') or file.endswith('.tsbuildinfo') or file == 'legacy_caps_audit.py':
                continue
                
            filepath = os.path.join(root, file)
            if not check_file(filepath):
                violations.append(filepath)
                
    if violations:
        print("Violations found in the following files (missing 'LEGACY' in a comment):")
        for v in violations:
            print(v)
        sys.exit(1)
    else:
        print("Audit passed: All files containing 'legacy' have 'LEGACY' in a comment.")
        sys.exit(0)

if __name__ == '__main__':
    main()

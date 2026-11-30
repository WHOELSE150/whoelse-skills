#!/usr/bin/env python3
"""Limited structural lint: simple scalar frontmatter and local Markdown links, not a YAML parser."""
import pathlib, re, sys

def check(root):
    errors=[]
    p=root/'SKILL.md'
    if not p.is_file(): return ['missing SKILL.md']
    try: text=p.read_text(encoding='utf-8')
    except (UnicodeError,OSError) as exc: return [f'cannot read SKILL.md: {exc}']
    m=re.match(r'\A---\s*\n(.*?)\n---\s*\n',text,re.S)
    if not m: return ['missing frontmatter boundaries']
    fields={}
    for line in m.group(1).splitlines():
        k, sep, v=line.partition(':')
        if not sep or not re.fullmatch(r'[a-z-]+', k) or k in fields: errors.append('unsupported or duplicate frontmatter: '+line); continue
        fields[k]=v.strip().strip('"\'')
    name=fields.get('name',''); desc=fields.get('description','')
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) or len(name)>64: errors.append('invalid name')
    if name!=root.name: errors.append('name does not match directory')
    if not desc or len(desc)>1024 or desc in ('>','>-','|','|-'): errors.append('description missing, too long, or unsupported multiline')
    for file in root.rglob('*.md'):
        try: content=file.read_text(encoding='utf-8')
        except (OSError,UnicodeError) as e: errors.append(f'{file}: {e}'); continue
        # Also check backticked, skill-root-relative references used by the entry point.
        for ref in re.findall(r'`((?:references|scripts|assets)/[A-Za-z0-9_./-]+\.(?:md|py|js|mjs))`', content):
            if not (root/ref).exists(): errors.append(f'{file.relative_to(root)}: missing resource {ref}')
        for link in re.findall(r'(?<!!)\[[^\]]+\]\(([^ )]+)(?:\s+[^)]*)?\)',content):
            if re.match(r'^(https?://|mailto:|#)',link): continue
            dest=link.split('#')[0]
            if dest and not (file.parent/dest).exists(): errors.append(f'{file.relative_to(root)}: missing link {link}')
    return errors

def main():
    if len(sys.argv)!=2: print('usage: validate.py SKILL_DIRECTORY',file=sys.stderr); return 2
    root=pathlib.Path(sys.argv[1]); errors=check(root)
    if errors:
        for e in errors: print('FAIL:',e)
        return 1
    print('PASS: limited scalar-frontmatter and Markdown-link checks (not full YAML, runtime or behavior)'); return 0
if __name__=='__main__': sys.exit(main())

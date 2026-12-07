#!/usr/bin/env python3
"""Regenera .claude/skills y .claude/agents desde sistema-informes-v4.4.0/ (fuente única)."""
import re, os
S="sistema-informes-v4.4.0"
tools={"tutu":"Read, Write, Glob, Grep, Bash","tito":"Read, Glob, Grep, Bash","tata":"Read, Glob, Grep, WebSearch, WebFetch",
"tina":"Read, Glob, Grep, Write","titi":"Read, Write, Glob, Grep, WebSearch, WebFetch","teo":"Read, Glob, Grep, Bash","toto":"Read, Glob, Grep, Write, Edit, Bash"}
os.makedirs(".claude/agents",exist_ok=True)
for n in ["tor","tutu","tito","tata","tina","titi","teo","toto","contrato","bitacora"]:
    src=open(f"{S}/{n}.md",encoding="utf-8").read()
    skill=src.replace("`contrato.md`","`.claude/skills/contrato/SKILL.md`")
    os.makedirs(f".claude/skills/{n}",exist_ok=True)
    open(f".claude/skills/{n}/SKILL.md","w",encoding="utf-8").write(skill)
    if n in tools:
        m=re.match(r"---\nname: \w+\ndescription: (.*)\nversion: ([\d.]+)\n---\n(.*)",skill,re.S)
        desc,ver,body=m.groups()
        a=f"---\nname: informes-{n}\ndescription: {desc} Subagente del sistema de informes; lo invoca TOR.\ntools: {tools[n]}\n---\n\nLee primero `.claude/skills/contrato/SKILL.md` (prevalece sobre este texto). Trabaja sólo con el paquete que TOR te entregue.\n{body}"
        open(f".claude/agents/informes-{n}.md","w",encoding="utf-8").write(a)
print("sincronizado")

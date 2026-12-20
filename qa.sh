#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
for path in agent/persona.md agent/knowledge/security-basics.md; do
  test -s "$path"
  grep -Fq "$path" AGENTS.md
done
for skill in vulnerability-analysis incident-analysis; do
  dir="skills/$skill"
  grep -Fq "| \`$dir/SKILL.md\` |" AGENTS.md
  test -s "$dir/README.md"
  awk -v name="$skill" 'NR==1 && $0=="---"{n++}
    NR==2 && $0=="name: " name{n++}
    NR==3 && /^description: .+/{n++}
    NR==4 && $0=="---"{n++}
    /^## Processo$/{p=1}
    END{exit !(n==4 && p)}' "$dir/SKILL.md"
done
for caso in A B C; do grep -q "^## $caso " examples/soc.md; done
echo "Estrutura conferida"
python3 -B -m unittest discover -s tests -v

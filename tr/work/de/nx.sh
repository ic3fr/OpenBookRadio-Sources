#!/bin/bash
# usage: nx.sh N  -> valide le lot N, commit, affiche le lot N+1
S=/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad; N=$(printf %03d $1); M=$(printf %03d $(($1+1)))
python3 -c "
import json;d=json.load(open('$S/trde/de/l$N.json'));l=json.load(open('$S/trde/lots/l$N.json'));assert sorted(map(int,d))==list(range(len(l))),('manque',set(range(len(l)))-set(map(int,d)))" || exit 1
cd /home/claude/openbookradio-sources && cp $S/trde/de/l$N.json tr/work/de/ && git add tr/work && git commit -q -m "Traduction allemande : lot $1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01WaysBdzzLRTXZZfHCN3fG2" && git push -q 2>/dev/null
[ -e $S/trde/lots/l$M.json ] && python3 -c "
import json;l=json.load(open('$S/trde/lots/l$M.json'))
for i,(k,f) in enumerate(l): print(i,'|',f)" || echo FIN

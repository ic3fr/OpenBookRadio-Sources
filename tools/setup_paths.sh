#!/bin/bash
# Les scripts du livre utilisent encore le chemin de la séance d'origine :
#   /tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad
# Ce script relie ce chemin au dépôt, pour que tout se construise dans n'importe quelle séance
# (Mac, iPhone, cloud). À lancer une fois au début d'une séance (build_release_fr.sh le fait seul).
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
P=/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad
mkdir -p "$(dirname "$P")"
[ -L "$P" ] || [ ! -e "$P" ] && ln -sfn "$ROOT" "$P"
echo "chemins prêts : $P -> $(readlink -f "$P")"

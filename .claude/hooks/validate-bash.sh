#!/usr/bin/env bash
# PreToolUse (Bash, PowerShell) : bloque les commandes dangereuses pour ce projet.
# Reçoit l'appel d'outil en JSON sur stdin ; code de sortie 2 = commande refusée, stderr est renvoyé à Claude.
input=$(cat)

refuser() {
  echo "Bloqué par validate-bash.sh : $1" >&2
  exit 2
}

# Le jeton Kaggle ne doit jamais être lu ni affiché
if grep -qiE 'access_token|kaggle\.json' <<<"$input"; then
  refuser "la commande touche au jeton Kaggle. Tester l'accès avec 'kaggle datasets list --mine'."
fi

# Pas de publication publique sur Kaggle sans demande explicite
if grep -qiE 'kaggle[^"]*--public|is_private[^,}]*false' <<<"$input"; then
  refuser "publication publique sur Kaggle. Les publications restent privées sauf demande explicite."
fi

# Pas de réécriture de l'historique partagé
if grep -qE 'git push[^"]*(--force|-f( |"|$))' <<<"$input"; then
  refuser "git push --force."
fi

exit 0

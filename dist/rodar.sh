#!/usr/bin/env bash
# RotaVerde - atalho de execução (Linux / macOS)
# Variaveis vazias => MODO DEMONSTRACAO (H2 em memoria). Para o Neon, preencha a URL JDBC.

export ROTAVERDE_DB_URL=""
export ROTAVERDE_DB_USER=""
export ROTAVERDE_DB_PASSWORD=""

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v java >/dev/null 2>&1 || { echo "Java nao encontrado. Instale o JDK 21."; exit 1; }
exec java -jar "$DIR/rotaverde-1.0.0.jar" "$@"

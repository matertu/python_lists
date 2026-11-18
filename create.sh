#!/usr/bin/env bash

QUANTIDADE=${1:-6}
SUB_DIR=${2:-"./M03"}
PREFIXO=${3:-"ex"}

echo "Criando $QUANTIDADE diretorios em '$SUB_DIR'..."
mkdir -p "${SUB_DIR}"

for i in $(seq 0 "$QUANTIDADE"); do
    NOME_DIR="${SUB_DIR}/${PREFIXO}${i}"
    
    mkdir -p "$NOME_DIR"
    touch "${NOME_DIR}/arq.py"
done

echo "Concluído!"


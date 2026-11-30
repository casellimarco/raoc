#!/bin/bash
source ~/.secrets

DAY=${1:-$(date +'%-d')}
YEAR=${2:-$(date +'%Y')}
LANGUAGE=${3:-python}

mkdir -p ${YEAR}
PPATH=${YEAR}/${DAY}

# if LANGUAGE is rust then
if [ $LANGUAGE = "rust" ]; then
    cargo new ${PPATH}a
    cargo new ${PPATH}b
    code ${PPATH}a/src/main.rs ${PPATH}b/src/main.rs
else
    mkdir -p ${PPATH}
    echo "from aocd import data" >> ${PPATH}/main.py
    code ${PPATH}/main.py
fi
# gives time to vsc process to complete in order to have as end state the browser in foreground 
sleep 1

cd ${PPATH}
URL=https://adventofcode.com/${YEAR}/day/${DAY}
if [[ "$OSTYPE" == darwin* ]]; then
    open "$URL"
elif [[ "$OSTYPE" == linux* ]]; then
    browse "$URL"
else
    printf 'Unsupported operating system: %s\n' "$OSTYPE" >&2
fi


if [ $LANGUAGE = "rust" ]; then
    curl -b session=${AOC_SESSION} $URL/input > ${PPATH}a/input.txt
    cp ${PPATH}a/input.txt ${PPATH}b/input.txt
fi

#!/bin/sh
# Copy the INPI pipeline's summary outputs into the report folder (run from the report folder,
# after rerunning the pipeline in ../../data/inpi_ai_patents/).
set -e
cd "$(dirname "$0")/.."
cp ../../data/inpi_ai_patents/by_year.csv ../../data/inpi_ai_patents/top_applicants.csv ../../data/inpi_ai_patents/palmares_2025_ai.csv data/patents/
echo "copied patent summaries to data/patents/"

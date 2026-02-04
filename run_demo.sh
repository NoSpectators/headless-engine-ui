#!/usr/bin/env bash
set -e
cd fortran && make
cd ../frontend && streamlit run app.py

#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
python3 sextic.py
python3 jacobian.py
python3 nonlinear.py
python3 packing.py
python3 binary.py
python3 weighted.py
g++ -std=c++17 -O3 -march=native wrank.cpp -o wrank
./wrank
g++ -std=c++17 -O3 -march=native upper.cpp -o upper
python3 exact_rank.py
g++ -std=c++17 -O3 -march=native surface_rank.cpp -o surface_rank
python3 surfaces.py
python3 transcription.py
python3 neighbors.py

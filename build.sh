set -eu
if test -d 202609-citibike-tripdata; then
  python src/preprocess.py
fi
python src/visualize.py
python src/app.py
python tests/check.py

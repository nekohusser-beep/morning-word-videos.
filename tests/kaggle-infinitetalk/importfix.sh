# import generate_infinitetalk; pip-install whatever module is missing; repeat
cd /tmp/it
declare -A MAP=([cv2]=opencv-python [skimage]=scikit-image [yaml]=pyyaml [PIL]=pillow [sklearn]=scikit-learn [sentencepiece]=sentencepiece [google]=protobuf)
for i in $(seq 1 15); do
  err=$(python -c "import sys;sys.argv=['x'];import generate_infinitetalk" 2>&1 | grep -E "^(ModuleNotFoundError|ImportError):" | tail -1)
  [ -z "$err" ] && { echo "IMPORT OK"; break; }
  echo "IMPORTFIX: $err"
  mod=$(echo "$err" | sed -n "s/.*No module named '\([^'.]*\).*/\1/p")
  [ -z "$mod" ] && { echo "IMPORTFIX cannot auto-fix"; break; }
  pkg=${MAP[$mod]:-$mod}; pip install -q "$pkg" >/dev/null 2>&1 || echo "PIPFAIL $pkg"
done

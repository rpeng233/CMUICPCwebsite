#!/bin/bash
# Generates the test data of every problem locally, then runs every solution on it.
#   bash run_all.sh            all problems
#   bash run_all.sh A G K      only these problems
#   bash run_all.sh --record   also rewrite X/checksums.sha256 from the files just produced
# Needs g++ (C++17), python3, sha256sum.  Nothing it writes is committed (see .gitignore).
cd "$(dirname "$0")" || exit 1
ROOT=$PWD
BIN=$ROOT/build
mkdir -p "$BIN"
RECORD=0
PROBS=()
for a in "$@"; do
  if [ "$a" = "--record" ]; then RECORD=1; else PROBS+=("$a"); fi
done
[ ${#PROBS[@]} -eq 0 ] && PROBS=(A B C D E F G H I J K L M)
CXX="g++ -O2 -std=c++17 -w"

gen() {  # writes every NN.in of problem $1 into the current folder
  case $1 in
    B) python3 gen.py write && python3 gen.py write-big ;;
    G) $CXX -o "$BIN/G_gen" gen.cpp && cp hand/01.in hand/02.in . &&
       for i in $(seq 3 40); do "$BIN/G_gen" "$i" 2> /dev/null > "$(printf %02d "$i").in" || return 1; done ;;
    H) python3 gen.py > /dev/null ;;
    J) python3 gen.py --full . ;;
    K) python3 gen.py --all . ;;
    *) python3 gen.py ;;
  esac
}

status=0
for X in "${PROBS[@]}"; do
  cd "$ROOT/$X" || exit 1
  rm -f [0-9]*.in [0-9]*.ans
  $CXX -o "$BIN/$X" "../$X.cpp" || { echo "$X: solution does not compile"; status=1; continue; }
  gen "$X" > /dev/null || { echo "$X: generator failed"; status=1; continue; }
  tests=0; invalid=0; failed=0; worst=0
  case $X in B|H) $CXX -o "$BIN/${X}_checker" checker.cpp ;; I) $CXX -o "$BIN/I_interactor" interactor.cpp ;; esac
  for f in [0-9]*.in; do
    tests=$((tests+1)); t=${f%.in}
    python3 validator.py < "$f" > /dev/null 2>&1 || invalid=$((invalid+1))
    [ "$X" = I ] && continue          # interactive: answers come from gen.py, the games are played below
    s=$(date +%s%N)
    timeout 30 "$BIN/$X" < "$f" > "$t.ans" || failed=$((failed+1))
    e=$(( ($(date +%s%N)-s)/1000000 )); [ "$e" -gt "$worst" ] && worst=$e
    case $X in
      B) "$BIN/B_checker" "$f" "$t.ans" "$t.ans" > /dev/null 2>&1 || failed=$((failed+1)) ;;
      H) "$BIN/H_checker" "$f" "$t.ans" > /dev/null 2>&1 || failed=$((failed+1)) ;;
    esac
  done
  extra=""
  if [ "$X" = I ]; then
    ln -sf "$BIN/I_interactor" interactor
    out=$(python3 run.py "$BIN/I" 2>&1 | tail -1); rm -f interactor
    case $out in "runs failed: 0;"*) ;; *) failed=$((failed+1)) ;; esac
    extra=" interactor: $out"
  fi
  # checksums: inputs of every problem; answers too where the output is unique
  case $X in B|H) files=([0-9]*.in) ;; *) files=([0-9]*.in [0-9]*.ans) ;; esac
  if [ $RECORD = 1 ] && [ $invalid -eq 0 ] && [ $failed -eq 0 ]; then sha256sum "${files[@]}" > checksums.sha256; fi
  if sha256sum -c --quiet checksums.sha256 > /dev/null 2>&1 &&
     [ "$(wc -l < checksums.sha256)" -eq ${#files[@]} ]; then sums=ok; else sums=MISMATCH; status=1; fi
  [ $invalid -ne 0 ] || [ $failed -ne 0 ] && status=1
  echo "$X: tests=$tests invalid=$invalid failed=$failed checksums=$sums worst=${worst}ms$extra"
done
[ $status = 0 ] && echo "ALL OK" || echo "SOMETHING FAILED"
exit $status

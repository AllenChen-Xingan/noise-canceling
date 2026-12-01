#!/bin/bash
# exp025 正式评测本机判读（evalcmp）。正本流程：cloud-run.md 第六节；这里只改三处：
#  1) 路径一律相对 evalrun 根目录（compare.md / accept.md 会把输入路径原样写进去，绝对路径会把家目录带进公开仓库）
#  2) 按 clips.jsonl 里的 system 字段把取回的各份成绩单链接到 _tmp/formal/<系统名>/，不靠 RUN 名猜
#  3) 分两批：A 批（要 orig + a-s0/1/2，机 5 的 4 份）· B 批（要 a-s1 + b-s0/1/2，机 6 的 3 份）。不必等全部 7 份
# 用法（都在 ../noise_canceling-evalrun 根目录下，bash）：
#   bash <本文件> map <取回目录，可多个>   # 找出每份成绩单、核 480 行和单一系统、建链接
#   bash <本文件> a                         # 6 份 compare + accept-a-vs-orig
#   bash <本文件> b                         # 6 份 compare + accept-b-vs-a
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
test "$(git rev-parse HEAD)" = 2a07e8ed2d77d30a700933f77727d48fc7229379 || { echo "evalrun 不在 2a07e8ed"; exit 1; }
test -z "$(git status --porcelain --untracked-files=no)" || { echo "evalrun 有改动"; exit 1; }
V=target/release/vdn-eval; S=src/eval/suite/scenes.json; T=rail-air-cabin,canteen,meeting-room,transit-hub
C=_tmp/formal            # 相对路径，进 compare.md 的就是这个
mkdir -p $C/cmp

case "${1:-}" in
map)
  shift
  for root in "$@"; do
    find "$root" -name clips.jsonl | while read -r f; do
      d=$(dirname "$f")
      n=$(grep -c . "$f"); test "$n" -ge 480 || { echo "跳过 ${f}（${n} 行，当作分片）"; continue; }
      python3 - "$f" <<'PY' || exit 1
import json, sys
rows = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
systems = {r["system"] for r in rows}
assert len(systems) == 1, ("不止一个系统", systems)
print(f"{sys.argv[1]}  行数 {len(rows)}  系统 {systems.pop()}")
assert len(rows) == 480, "不是 480 行"
PY
      sys=$(head -1 "$f" | python3 -c 'import json,sys; print(json.load(sys.stdin)["system"])')
      case "$sys" in exp025-orig|exp025-a-s[012]|exp025-b-s[012]) ;; *) echo "跳过系统 ${sys}（$f）"; continue;; esac
      test ! -e "$C/$sys" || { echo "${sys} 已有链接，先核：$(readlink "$C/$sys")"; exit 1; }
      ln -s "$(cd "$d" && pwd -P)" "$C/$sys"
      test -f "$C/$sys/scorecard.json" || { echo "${sys} 缺 scorecard.json"; exit 1; }
    done
  done
  ls -l $C | grep -- '->' ;;
a)
  for x in exp025-orig exp025-a-s0 exp025-a-s1 exp025-a-s2; do test -f $C/$x/clips.jsonl || { echo "缺 ${x}"; exit 1; }; done
  for s in 0 1 2; do $V compare --a $C/exp025-orig/clips.jsonl --b $C/exp025-a-s$s/clips.jsonl --by-scene --out $C/cmp/a-s$s-vs-orig; done
  for p in 0-1 0-2 1-2; do x=${p%-*}; y=${p#*-}; $V compare --a $C/exp025-a-s$x/clips.jsonl --b $C/exp025-a-s$y/clips.jsonl --by-scene --out $C/cmp/noise-a-s$x-s$y; done
  $V accept --suite $S --scenes $T \
    --vs $C/cmp/a-s1-vs-orig/compare.json --vs $C/cmp/a-s0-vs-orig/compare.json --vs $C/cmp/a-s2-vs-orig/compare.json \
    --noise $C/cmp/noise-a-s0-s1/compare.json --noise $C/cmp/noise-a-s0-s2/compare.json --noise $C/cmp/noise-a-s1-s2/compare.json \
    --card-a $C/exp025-orig/scorecard.json --card-b $C/exp025-a-s1/scorecard.json --out $C/accept-a-vs-orig ;;
b)
  for x in exp025-a-s1 exp025-b-s0 exp025-b-s1 exp025-b-s2; do test -f $C/$x/clips.jsonl || { echo "缺 ${x}"; exit 1; }; done
  for s in 0 1 2; do $V compare --a $C/exp025-a-s1/clips.jsonl --b $C/exp025-b-s$s/clips.jsonl --by-scene --out $C/cmp/b-s$s-vs-a-s1; done
  for p in 0-1 0-2 1-2; do x=${p%-*}; y=${p#*-}; $V compare --a $C/exp025-b-s$x/clips.jsonl --b $C/exp025-b-s$y/clips.jsonl --by-scene --out $C/cmp/noise-b-s$x-s$y; done
  $V accept --suite $S --scenes $T \
    --vs $C/cmp/b-s1-vs-a-s1/compare.json --vs $C/cmp/b-s0-vs-a-s1/compare.json --vs $C/cmp/b-s2-vs-a-s1/compare.json \
    --noise $C/cmp/noise-b-s0-s1/compare.json --noise $C/cmp/noise-b-s0-s2/compare.json --noise $C/cmp/noise-b-s1-s2/compare.json \
    --card-a $C/exp025-a-s1/scorecard.json --card-b $C/exp025-b-s1/scorecard.json --out $C/accept-b-vs-a ;;
*) echo "用法：map <目录…> | a | b"; exit 2 ;;
esac

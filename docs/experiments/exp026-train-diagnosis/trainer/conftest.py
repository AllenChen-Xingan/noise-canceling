"""让测试能 import 本目录的脚本，以及 exp025 trainer（`T/`，只读）。

`T/` 是诊断脚本 import 的训练代码正本（模型、损失、数据、梯度裁剪统计）；这里只加路径，不复制任何逻辑。
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = HERE.parents[1] / "exp025-gtcrn-train" / "trainer"

for p in (str(HERE), str(T)):
    if p not in sys.path:
        sys.path.insert(0, p)

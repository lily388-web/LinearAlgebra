"""演示使用 NumPy 创建向量以及向量的标量乘法。"""

import numpy as np


def main() -> None:
    """创建一个向量并输出它的标量倍数。"""
    vector = np.array([1, 2, 3])

    print("a =", vector)
    print("2a =", 2 * vector)
    print("5a =", 5 * vector)


if __name__ == "__main__":
    main()

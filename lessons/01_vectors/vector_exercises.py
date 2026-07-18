"""练习 NumPy 向量的加法、减法和标量乘法。"""

import numpy as np


def main() -> None:
    """计算并输出两个向量的基本运算结果。"""
    vector_a = np.array([3, 5, 7])
    vector_b = np.array([2, 4, 6])

    print("a =", vector_a)
    print("b =", vector_b)
    print("a + b =", vector_a + vector_b)
    print("a - b =", vector_a - vector_b)
    print("3a =", 3 * vector_a)
    print("2b =", 2 * vector_b)


if __name__ == "__main__":
    main()

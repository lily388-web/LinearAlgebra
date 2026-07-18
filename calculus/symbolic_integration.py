"""使用 SymPy 计算函数 x * exp(x) 的不定积分。"""

import sympy as sp


def main() -> None:
    """计算并输出符号积分结果。"""
    x = sp.symbols("x")
    expression = x * sp.exp(x)
    result = sp.integrate(expression, x)

    print(result)


if __name__ == "__main__":
    main()

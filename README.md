# LinearAlgebra

这是一个面向个人学习的 Python 项目，用于学习线性代数、NumPy 和相关数学工具，并逐步过渡到优化算法与机器学习。

## 项目目标

- 掌握 Python 和 NumPy 的基础用法。
- 通过代码理解向量、矩阵、线性方程组等线性代数概念。
- 学习梯度下降等优化算法。
- 为线性回归、主成分分析（PCA）等机器学习内容打好基础。

## 学习路线

1. Python 与 NumPy 基础
2. 向量及其基本运算
3. 矩阵与线性方程组
4. 向量空间、基、维数与秩
5. 行列式
6. 特征值、特征向量与对角化
7. 正交投影与最小二乘
8. 梯度下降等优化方法
9. 线性回归、PCA 等机器学习应用

## 当前完成内容

- 使用 NumPy 创建向量。
- 向量加法、减法和标量乘法。
- 使用 SymPy 进行简单的符号积分。
- 对函数 `f(x) = x²` 进行一维梯度下降。

## 目录结构

```text
lessons/       线性代数课程代码和练习
calculus/      微积分相关代码
applications/  优化算法和机器学习应用
notebooks/     Jupyter 实验和可视化
tests/         自动测试代码
notes/         公式、学习笔记和错题总结
```

## 环境准备

建议使用 Python 3，并安装当前示例所需的依赖：

```powershell
python -m pip install numpy sympy
```

## 运行代码

在项目根目录执行：

```powershell
python lessons/01_vectors/vector_basics.py
python lessons/01_vectors/vector_exercises.py
python calculus/symbolic_integration.py
python applications/optimization/gradient_descent_1d.py
```

后续学习内容会按主题继续添加到相应目录中。

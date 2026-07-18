"""演示对函数 f(x) = x^2 进行一维梯度下降。"""


def main() -> None:
    """从 x=10 开始进行 20 次梯度下降迭代。"""
    x = 10.0
    learning_rate = 0.1

    for _ in range(20):
        gradient = 2 * x
        x = x - learning_rate * gradient
        print(x)


if __name__ == "__main__":
    main()

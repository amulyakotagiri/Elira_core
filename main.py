from kernel.kernel import Kernel


def main():
    kernel = Kernel()

    kernel.start()
    print(kernel.status())
    print(kernel.info())
    kernel.stop()


if __name__ == "__main__":
    main()
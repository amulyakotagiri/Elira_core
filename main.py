from kernel.kernel import Kernel


def main():
    kernel = Kernel()

    kernel.start()
    print(kernel.status())
    kernel.stop()


if __name__ == "__main__":
    main()
from kernel.state import KernelState


class Kernel:
    """The central runtime of ELIRA Core."""

    def __init__(self):
        self.name = "ELIRA Kernel"
        self.version = "0.1.0"
        self._state = KernelState.STOPPED

    def start(self):
        """Start the ELIRA Kernel."""

        if self._state == KernelState.RUNNING:
            print("Kernel is already running.")
            return

        self._state = KernelState.STARTING
        print("Starting ELIRA Kernel...")

        # Future initialization will happen here.

        self._state = KernelState.RUNNING
        print("ELIRA Kernel is running.")

    def status(self):
        """Return the current state of the kernel."""
        return self._state

    def stop(self):
        """Stop the ELIRA Kernel."""

        if self._state == KernelState.STOPPED:
            print("Kernel is already stopped.")
            return

        self._state = KernelState.STOPPING
        print("Stopping ELIRA Kernel...")

        # Future shutdown logic will happen here.

        self._state = KernelState.STOPPED
        print("ELIRA Kernel stopped.")
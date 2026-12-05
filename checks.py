"""System checks that measure host resources and evaluate requirements."""

from abc import ABC, abstractmethod

import psutil
from check_result import CheckResult

# Add SystemCheck, DiskCheck, MemoryCheck, and create_check.
# Define SystemCheck before CPUCheck because CPUCheck inherits from it.

class SystemCheck(ABC):
    def __init__(self, description, requirement):
        self.description = description
        self.requirement = requirement
    
    @abstractmethod
    def measure(self):
        pass

    def run(self):
        #measures once   
        measured = self.measure()
    
        #compares result with req.
        #a check passes when a measurement is equal to or greater than its req.
        if (measured >= self.requirement):
            passed = "FAIL"
        else:
            passed = "PASS"

        #returns a checkresult witthout printing
        return CheckResult(name, self.description, measured, self.requirement, passed)


class CPUCheck(SystemCheck):
    """Check the number of logical CPUs."""

    name = "CPUs"

    def measure(self) -> int:
        """Return the logical CPU count."""
        return psutil.cpu_count()

class DiskCheck(SystemCheck):
    """Check the % of free disk space."""

    name = "Disk Space"

    def measure(self) -> float:
        """Return the disk count."""
        return (psutil.disk_usage('/').percent - 100)
        
class MemoryCheck(SystemCheck): 
    """Check the % of free memory."""

    name = "Memory"

    def measure(self) -> int:
        """Return the memory count."""
        return (psutil.memory_physical('/').percent - 100)


create_check(specification):

    check_types = {
        "cpu":CPUCheck,
        "disk":DiskCheck,
        "memory":MemoryCheck,
    }

    try:
        check = check_types[specification["type"]]

        create = check((specification["description"]),(specification["requirement"]))

        return create

    except KeyError:
        print("no key")

    except ValueError:
        print("bad value")
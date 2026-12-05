

class AuditReport(results, audit_id, audit_description):
    
    def __init__(self, passed):
        self.name = name
        self.description = description
        self.measured = measured
        self.requirement = requirement
        self.passed = passed

    def to_dict(self):
        {
            "Name:":self.name,
            "Description:":self.description,
            "Measured:":self.measured,
            "Requirement:":self.requirement,
            "Result:":self.passed
        }

    def __str__(self):
        #in the instructions it didnt say to include name but i did just in case
        return f"Name:{self.name}, Description:{self.description}, Measured:{self.measured}, Requirement:{self.requirement}, Result:{self.passed}"

result = CheckResult(name, description, measured, requirement, passed)

print(result.name)
print(result.description)
print(result.measured)
print(result.requirement)
print(result.result) 


    
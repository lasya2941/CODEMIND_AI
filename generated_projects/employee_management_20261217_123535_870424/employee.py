class Employee:
    def __init__(self, emp_id: str, name: str, department: str, salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def to_dict(self) -> dict:
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "salary": self.salary
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Employee':
        return cls(
            emp_id=data["emp_id"],
            name=data["name"],
            department=data["department"],
            salary=float(data["salary"])
        )

    def __str__(self) -> str:
        return f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department} | Salary: ${self.salary:,.2f}"

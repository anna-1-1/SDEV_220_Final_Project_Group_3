#Implement Job Scheduling
#Schedule painting projects
#Assign painters to jobs
#Track project start and completion dates
#Implement Materials Tracking
#Record paint and supply requirements
#Track material usage per job
#Monitor inventory levels

class PaintingJob:
    def __init__(self, job_id, project_name, painter,
                 start_date, completion_date):
        self.job_id = job_id
        self.project_name = project_name
        self.painter = painter
        self.start_date = start_date
        self.completion_date = completion_date

    def display_job(self):
        print(f"\nJob ID: {self.job_id}")
        print(f"Project: {self.project_name}")
        print(f"Painter: {self.painter}")
        print(f"Start Date: {self.start_date}")
        print(f"Completion Date: {self.completion_date}")


class Material:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

    def use_material(self, amount):
        if amount <= self.quantity:
            self.quantity -= amount
            print(f"{amount} units of {self.name} used.")
        else:
            print("Insufficient inventory.")

    def display_inventory(self):
        print(f"{self.name}: {self.quantity} units available")


# ----------------------------
# Job Scheduling
# ----------------------------
job1 = PaintingJob(
    101,
    "Office Building",
    "John Smith",
    "2026-12-01",
    "2026-12-10"
)

job1.display_job()

# ----------------------------
# Materials Tracking
# ----------------------------
paint = Material("Blue Paint", 100)
brushes = Material("Brushes", 25)

print("\nCurrent Inventory:")
paint.display_inventory()
brushes.display_inventory()

print("\nMaterial Usage:")
paint.use_material(20)
brushes.use_material(5)

print("\nUpdated Inventory:")
paint.display_inventory()
brushes.display_inventory()

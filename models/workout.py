from abc import ABC,abstractmethod
class WorkoutPlan(ABC):
    def __init__(self,plan_name,excersises,workout_days):
        self.plan_name = plan_name
        self.excersises = excersises
        self.workout_days = workout_days
    @abstractmethod
    def show_plan(self):
        pass
    def get_workout_details(self):
        return self.plan_name,self.excersises,self.workout_days
class Beginner(WorkoutPlan):
    def __init__(self,plan_name,excersises,workout_days):
        super().__init__(plan_name,excersises,workout_days)
    def show_plan(self):
        print("Beginner workout: Light exercises")
class Intermediate(WorkoutPlan):
    def __init__(self,plan_name,excersises,workout_days):
        super().__init__(plan_name,excersises,workout_days)
    def show_plan(self):
            print("Intermediate workout: Moderate exercises")
class Advanced(WorkoutPlan):
    def __init__(self,plan_name,excersises,workout_days):
        super().__init__(plan_name,excersises,workout_days)
    def show_plan(self):
            print("Advanced workout: Intense exercises")

# beginner = Beginner("Beginner", ["Pushups"], 3)
# intermediate = Intermediate("Intermediate", ["Bench Press"], 4)
# advanced = Advanced("Advanced", ["Deadlift"], 6)

# beginner.show_plan()
# intermediate.show_plan()
# advanced.show_plan()

class Nutrition:
    def info(self):
          print("Nutrition Information")
class Training:
    def info(self):
          print("Training Information")
class FitnessPlan(Training,Nutrition):
    def info(self):
              print("Fitness Plan Information")
    pass
# plan = FitnessPlan()
# plan.info()
# print(FitnessPlan.mro())
workout_plans = [
    Beginner("Beginner", ["Pushups"], 3),
    Intermediate("Intermediate", ["Bench Press"], 4),
    Advanced("Advanced", ["Deadlift"], 6)
]

for plan in workout_plans:
    plan_name,excercises,workout_days = plan.get_workout_details()
    print("Plan Name : ",plan_name)
    print("Excercises : ",excercises)
    print("Workout Days : ",workout_days)
    print()
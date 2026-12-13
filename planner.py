hereclass Planner:
    def create_plan(self, task):
        return {
            "task": task,
            "steps": [
                "Understand the task",
                "Find required skills",
                "Create execution plan",
                "Review before execution"
            ]
        }

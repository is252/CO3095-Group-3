# US18 - Task Reassignment

from source.task import Task



class TaskReassignment(Task):

    def reassign_task(self, task_id, new_member_id):

        # Validate task ID
        if type(task_id) is not int or task_id <= 0:
            raise ValueError("Invalid task ID.")

        # Validate new member ID
        if type(new_member_id) is not int or new_member_id <= 0:
            raise ValueError("Invalid member ID.")

        # Find the task
        selected_task = None

        for task in self.tasks:
            if task["task_id"] == task_id:
                selected_task = task
                break

        if selected_task is None:
            raise ValueError("Task does not exist.")

        # Check that the task is already assigned
        if selected_task["assigned_member"] is None:
            raise ValueError("Task has not been assigned.")

        # Prevent reassignment of completed tasks
        if selected_task["status"] == "Completed":
            raise ValueError("Completed tasks cannot be reassigned.")

        # Prevent reassignment to the same member
        if selected_task["assigned_member"] == new_member_id:
            raise ValueError("Task is already assigned to this member.")

        # Find the new team member
        selected_member = None

        for member in self.team_members:
            if member["member_id"] == new_member_id:
                selected_member = member
                break

        if selected_member is None:
            raise ValueError("Team member does not exist.")

        # Check project membership
        if selected_task["project_id"] not in selected_member["project_ids"]:
            raise ValueError("Team member does not belong to this project.")

        # Check availability
        if not selected_member["available"]:
            raise ValueError("Team member is not available.")

        # Check required skills
        for skill in selected_task["required_skills"]:
            if skill not in selected_member["skills"]:
                raise ValueError("Team member lacks the required skills.")

        # Calculate the new member's current workload
        current_workload = 0

        for task in self.tasks:
            if task["assigned_member"] == new_member_id:
                if task["status"] != "Completed":
                    current_workload += task["estimated_hours"]

        # Calculate workload after reassignment
        new_workload = (
            current_workload + selected_task["estimated_hours"]
        )

        # Check workload capacity
        if new_workload > selected_member["available_hours"]:
            raise ValueError("Team member workload capacity exceeded.")

        # Reassign the task
        selected_task["assigned_member"] = new_member_id

        return selected_task
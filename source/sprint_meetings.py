# US32 - Sprint Meetings Enables Scrum Masters to organise meetings for existing sprints,
# view scheduled meetings and modify their details when needed.

from datetime import date, time
from source.sprint import Sprint


class SprintMeetings(Sprint):

    def __init__(self, sprints=None, projects=None,
                 tasks=None, meetings=None):

        # Reuse the sprint, project and task collections from US11.
        super().__init__(sprints, projects, tasks)

        # Keep any existing meeting records or initialise an empty list if none exist.
        self.meetings = meetings if meetings is not None else []

    def validate_meeting(self, sprint_id, meeting_date,
                         meeting_time, purpose):

        # Check that the sprint ID is a whole number greater than zero.
        if type(sprint_id) is not int or sprint_id <= 0:
            raise ValueError("Invalid sprint ID.")

        # Find the existing sprint that matches the provided sprint ID.
        selected_sprint = None

        for sprint in self.sprints:
            if sprint["sprint_id"] == sprint_id:
                selected_sprint = sprint
                break

        if selected_sprint is None:
            raise ValueError("Sprint does not exist.")

        # Ensure the meeting date is valid and follows the YYYY-MM-DD format.
        try:
            parsed_date = date.fromisoformat(meeting_date)

            if parsed_date.isoformat() != meeting_date:
                raise ValueError("Invalid meeting date.")

        except (ValueError, TypeError):
            raise ValueError("Date must use YYYY-MM-DD format.")

        # Get the sprint's start and end dates to check when meetings can take place.
        sprint_start = date.fromisoformat(
            selected_sprint["start_date"]
        )

        sprint_end = date.fromisoformat(
            selected_sprint["end_date"]
        )

        # Prevent meetings from being scheduled before the sprint starts or after it ends.
        if parsed_date < sprint_start or parsed_date > sprint_end:
            raise ValueError("Meeting must be within sprint dates.")

        # Ensure the meeting time is valid and follows the HH:MM format.
        try:
            parsed_time = time.fromisoformat(meeting_time)

            if parsed_time.strftime("%H:%M") != meeting_time:
                raise ValueError("Invalid meeting time.")

        except (ValueError, TypeError):
            raise ValueError("Time must use HH:MM format.")

        # Prevent meetings from being created without a purpose.
        if not isinstance(purpose, str) or not purpose.strip():
            raise ValueError("Meeting purpose cannot be empty.")

        return purpose.strip()

    def schedule_meeting(self, sprint_id, meeting_date,
                         meeting_time, purpose):

        # Check that all meeting details are valid before saving the new meeting.
        purpose = self.validate_meeting(
            sprint_id, meeting_date, meeting_time, purpose
        )

        # Assign a new meeting ID by adding 1 to the highest existing ID.
        # If no meetings exist, start at 1.
        meeting_id = max(
            (meeting["meeting_id"] for meeting in self.meetings),
            default=0
        ) + 1

        # Store the meeting ID, associated sprint, date, time and purpose in a dictionary.
        new_meeting = {
            "meeting_id": meeting_id,
            "sprint_id": sprint_id,
            "date": meeting_date,
            "time": meeting_time,
            "purpose": purpose
        }

        self.meetings.append(new_meeting)

        return new_meeting

    def view_meetings(self, sprint_id):

        # Reject invalid sprint IDs before searching for meetings.
        if type(sprint_id) is not int or sprint_id <= 0:
            raise ValueError("Invalid sprint ID.")

        # Check whether the requested sprint exists.
        sprint_found = False

        for sprint in self.sprints:
            if sprint["sprint_id"] == sprint_id:
                sprint_found = True
                break

        if not sprint_found:
            raise ValueError("Sprint does not exist.")

        # Collect only the meetings belonging to the selected sprint.
        sprint_meetings = []

        for meeting in self.meetings:
            if meeting["sprint_id"] == sprint_id:
                sprint_meetings.append(meeting)

        return sprint_meetings

    def update_meeting(self, meeting_id, meeting_date,
                       meeting_time, purpose):

        # Make sure the meeting ID is a positive integer.
        if type(meeting_id) is not int or meeting_id <= 0:
            raise ValueError("Invalid meeting ID.")

        # Search for the existing meeting that needs to be updated.
        selected_meeting = None

        for meeting in self.meetings:
            if meeting["meeting_id"] == meeting_id:
                selected_meeting = meeting
                break

        if selected_meeting is None:
            raise ValueError("Meeting does not exist.")

        # Validate the new details before modifying the existing meeting.
        purpose = self.validate_meeting(
            selected_meeting["sprint_id"],
            meeting_date,
            meeting_time,
            purpose
        )

        # Update the meeting without changing its ID or associated sprint.
        selected_meeting["date"] = meeting_date
        selected_meeting["time"] = meeting_time
        selected_meeting["purpose"] = purpose

        return selected_meeting
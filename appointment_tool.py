# appointment_tool.py
# Author: Farah Fabre


class AppointmentBook:
    """Manages available appointment times."""

    def __init__(self, schedule):
        self.schedule = schedule

    def get_available_times(self, day):
        """Return available appointment times for a given day."""
        return self.schedule.get(day.lower(), "No appointments available.")

    def book_appointment(self, day, time):
        """Book an appointment if the requested time is available."""
        available = self.schedule.get(day.lower())

        if not available:
            return "No appointments available."

        if time not in available:
            return "That appointment time is not available."

        if isinstance(available, str):
            self.schedule[day.lower()] = []
            return "Appointment booked successfully."

        available.remove(time)
        return "Appointment booked successfully."

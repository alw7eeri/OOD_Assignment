# user.py
# Base User class and Guest subclass for the Scooter Rental Management System
from datetime import datetime


class User:
    """Abstract base class for all users of the SRMS."""

    def __init__(self, user_id: str, name: str, email: str, phone: str):
        self.user_id = user_id
        self.name    = name
        self.email   = email
        self.phone   = phone

    def login(self, password: str) -> bool:
        """Authenticate user. Implemented in subclasses."""
        raise NotImplementedError

    def logout(self) -> None:
        print(f'{self.name} has logged out.')

    def view_availability(self, stations: list) -> list:
        """Return all available scooters across all stations."""
        available = []
        for station in stations:
            available.extend(station.get_available_scooters())
        return available

    def view_stations(self, stations: list) -> list:
        """Return list of all stations."""
        return stations


class Guest(User):
    """An unregistered visitor. Can only browse — cannot rent or reserve."""

    def __init__(self, name: str, email: str, phone: str):
        # Guests have a temporary session ID
        super().__init__(f'guest_{id(self)}', name, email, phone)

    def login(self, password: str = None) -> bool:
        # Guests are not authenticated; always returns False
        return False

    def register(self, password: str, payment_info: str) -> 'Member':
        """Upgrade Guest to a full Member account."""
        import uuid
        from member import Member
        member = Member(
            member_id    = str(uuid.uuid4()),
            user_id      = str(uuid.uuid4()),
            name         = self.name,
            email        = self.email,
            phone        = self.phone,
            password     = password,
            payment_info = payment_info
        )
        print(f'Welcome, {self.name}! Your Member account has been created.')
        return member


# Avoid circular import — Member is defined in member.py but Guest.register returns one.
# We do a lazy import inside the method, so no top-level import is needed here.

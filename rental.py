# rental.py
# Rental class — records and manages a scooter rental transaction
from datetime import datetime


class Rental:
    """A single rental transaction linking a Member to a Scooter."""

    def __init__(self, rental_id: str, member, scooter, start_time: datetime):
        self.rental_id  = rental_id
        self.member     = member
        self.scooter    = scooter
        self.start_time = start_time
        self.end_time   = None
        self.duration   = 0.0          # minutes
        self.total_cost = 0.0          # PKR
        self.status     = 'active'     # active | overdue | disputed | completed | cancelled

    def calculate_cost(self) -> float:
        """
        Compute cost = duration (minutes) x scooter rate per minute.
        Raises an error if the rental has not ended yet.
        """
        if self.end_time is None:
            raise RuntimeError('Cannot calculate cost: rental not yet completed.')
        delta = (self.end_time - self.start_time).total_seconds() / 60.0
        self.duration   = round(delta, 2)
        self.total_cost = round(self.duration * self.scooter.rate_per_minute, 2)
        return self.total_cost

    def complete(self, end_time: datetime, station) -> None:
        """Finalise the rental: calculate cost, dock scooter, update status."""
        self.end_time = end_time
        self.calculate_cost()
        self.status = 'completed'
        # Return scooter to the given station
        station.dock_scooter(self.scooter)
        print(f'Rental {self.rental_id[:8]} completed. '
              f'Duration: {self.duration:.1f} min | Cost: PKR {self.total_cost:.2f}')

    def mark_overdue(self) -> None:
        """Called by scheduler when agreed duration is exceeded."""
        self.status = 'overdue'
        print(f'Rental {self.rental_id[:8]} is now OVERDUE. Penalty rate applies.')

    def dispute(self) -> None:
        """Mark rental as disputed (e.g., due to mid-ride fault)."""
        self.status = 'disputed'
        print(f'Rental {self.rental_id[:8]} is now DISPUTED. Admin review required.')

    def cancel(self) -> None:
        """Void the rental — admin action."""
        self.status = 'cancelled'
        print(f'Rental {self.rental_id[:8]} has been CANCELLED.')

    def __repr__(self):
        return (f'Rental({self.rental_id[:8]}, member={self.member.name}, '
                f'scooter={self.scooter.scooter_id[:8]}, status={self.status})')

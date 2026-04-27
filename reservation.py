# reservation.py
# Reservation class — manages advance bookings for scooters
import uuid
from datetime import datetime


class Reservation:
    """An advance booking. Can be promoted to a Rental when the member arrives."""

    def __init__(self, reservation_id, member, scooter, reserved_for: datetime, expires_at: datetime):
        self.reservation_id = reservation_id
        self.member         = member
        self.scooter        = scooter
        self.reserved_for   = reserved_for
        self.expires_at     = expires_at
        self.status         = 'pending'    # pending|confirmed|active|converted|expired|cancelled

    def confirm(self) -> None:
        """System confirms the reservation and soft-locks the scooter."""
        self.scooter.update_status('reserved')
        self.status = 'confirmed'
        print(f'Reservation {self.reservation_id[:8]} confirmed for {self.member.name}.')

    def cancel(self) -> None:
        """Member cancels before the reservation window opens."""
        self.scooter.update_status('available')
        self.status = 'cancelled'
        print(f'Reservation {self.reservation_id[:8]} cancelled. Scooter released.')

    def expire(self) -> None:
        """System auto-expires when member does not show up."""
        self.scooter.update_status('available')
        self.status = 'expired'
        print(f'Reservation {self.reservation_id[:8]} expired (no-show).')

    def convert_to_rental(self, station) -> 'Rental':
        """Member arrived on time — promote this reservation to a full Rental."""
        from rental import Rental

        self.status = 'converted'
        station.release_scooter(self.scooter.scooter_id)
        self.scooter.unlock()
        self.scooter.update_status('in_use')

        rental = Rental(
            rental_id  = str(uuid.uuid4()),
            member     = self.member,
            scooter    = self.scooter,
            start_time = datetime.now()
        )
        print(f'Reservation converted to Rental {rental.rental_id[:8]}.')
        return rental

    def __repr__(self):
        return (f'Reservation({self.reservation_id[:8]}, '
                f'member={self.member.name}, status={self.status})')

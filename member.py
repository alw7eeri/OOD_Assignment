# member.py
# Registered Member class — handles rentals, reservations, and fault reporting
import uuid
from datetime import datetime
from user import User


class Member(User):
    """A registered user with full rental and reservation privileges."""

    def __init__(self, member_id, user_id, name, email, phone, password, payment_info):
        super().__init__(user_id, name, email, phone)
        self.member_id           = member_id
        self._password           = password        # stored hashed in production
        self.payment_info        = payment_info
        self.balance             = 0.0
        self.rental_history      = []              # list of Rental objects
        self.reservation_history = []              # list of Reservation objects

    def login(self, password: str) -> bool:
        """Validate password. Returns True on success."""
        if self._password == password:
            print(f'{self.name} logged in successfully.')
            return True
        print('Login failed: incorrect password.')
        return False

    def rent_scooter(self, scooter, station, duration_minutes: float):
        """Create and start a Rental for the given scooter."""
        from rental import Rental

        # Guard: scooter must be available
        if not scooter.is_available():
            print(f'Scooter {scooter.scooter_id} is not available.')
            return None

        # Guard: station must have the scooter
        if not station.release_scooter(scooter.scooter_id):
            print('Could not release scooter from station.')
            return None

        # Unlock the scooter hardware
        scooter.unlock()
        scooter.update_status('in_use')

        # Create the rental record
        rental = Rental(
            rental_id  = str(uuid.uuid4()),
            member     = self,
            scooter    = scooter,
            start_time = datetime.now()
        )
        self.rental_history.append(rental)
        print(f'Rental {rental.rental_id[:8]} started for {self.name}.')
        return rental

    def reserve_scooter(self, scooter, reserved_for: datetime, expires_at: datetime):
        """Create a Reservation for a future time slot."""
        from reservation import Reservation

        if not scooter.is_available():
            print(f'Scooter {scooter.scooter_id} cannot be reserved.')
            return None

        reservation = Reservation(
            reservation_id = str(uuid.uuid4()),
            member         = self,
            scooter        = scooter,
            reserved_for   = reserved_for,
            expires_at     = expires_at
        )
        reservation.confirm()
        self.reservation_history.append(reservation)
        print(f'Reservation {reservation.reservation_id[:8]} confirmed.')
        return reservation

    def return_scooter(self, rental, station) -> None:
        """End an active rental and dock the scooter."""
        rental.complete(datetime.now(), station)
        print(f'Scooter returned. Total cost: PKR {rental.total_cost:.2f}')

    def view_rental_history(self) -> list:
        """Return all past rentals for this member."""
        return self.rental_history

    def report_faulty(self, scooter, description: str):
        """Report a fault; triggers maintenance record creation."""
        from maintenance_record import MaintenanceRecord

        record = MaintenanceRecord(
            record_id         = str(uuid.uuid4()),
            scooter           = scooter,
            issue_description = description
        )
        scooter.update_status('maintenance')
        print(f'Fault reported for scooter {scooter.scooter_id[:8]}. Maintenance record created.')
        return record

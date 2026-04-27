# scooter.py
# Scooter class — models a physical scooter in the rental fleet


class Scooter:
    """Represents a physical scooter. Tracks status, battery, and location."""

    # Valid scooter types and their per-minute rates (PKR)
    RATES = {'standard': 5.0, 'premium': 9.0}

    def __init__(self, scooter_id: str, scooter_type: str, battery_level: float, station_id: str):
        if scooter_type not in self.RATES:
            raise ValueError(f'Invalid type: {scooter_type}. Must be standard or premium.')
        self.scooter_id      = scooter_id
        self.type            = scooter_type
        self.battery_level   = battery_level    # 0.0 – 100.0
        self.status          = 'available'       # available | reserved | in_use | maintenance
        self.location        = station_id        # station ID when docked; GPS when in use
        self.rate_per_minute = self.RATES[scooter_type]

    def unlock(self) -> bool:
        """Send hardware unlock command. Returns True on success."""
        print(f'Scooter {self.scooter_id} unlocked.')
        return True

    def lock(self) -> None:
        """Send hardware lock command."""
        print(f'Scooter {self.scooter_id} locked.')

    def update_battery(self, level: float) -> None:
        """Update battery level (0-100)."""
        self.battery_level = max(0.0, min(100.0, level))

    def update_status(self, new_status: str) -> None:
        """Change operational status."""
        valid = {'available', 'reserved', 'in_use', 'maintenance'}
        if new_status not in valid:
            raise ValueError(f'Invalid status: {new_status}')
        self.status = new_status
        print(f'Scooter {self.scooter_id} status -> {new_status}')

    def update_location(self, location: str) -> None:
        """Update GPS or station reference."""
        self.location = location

    def is_available(self) -> bool:
        """Returns True only if status is available and battery > 20%."""
        return self.status == 'available' and self.battery_level > 20.0

    def __repr__(self):
        return (f'Scooter({self.scooter_id[:8]}, type={self.type}, '
                f'battery={self.battery_level:.0f}%, status={self.status})')

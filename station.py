# station.py
# Station class — manages a physical docking station and its scooters


class Station:
    """A docking station. Enforces capacity and scooter management."""

    def __init__(self, station_id: str, name: str, location: str, capacity: int):
        self.station_id = station_id
        self.name       = name
        self.location   = location
        self.capacity   = capacity
        self._scooters  = []           # list of Scooter objects currently docked

    @property
    def available_slots(self) -> int:
        return self.capacity - len(self._scooters)

    def get_available_scooters(self) -> list:
        """Return scooters with status 'available'."""
        return [s for s in self._scooters if s.is_available()]

    def dock_scooter(self, scooter) -> bool:
        """Accept a returning scooter. Fails if station is full."""
        if self.available_slots <= 0:
            print(f'Station {self.name} is full. Cannot dock scooter.')
            return False
        scooter.update_status('available')
        scooter.update_location(self.station_id)
        scooter.lock()
        self._scooters.append(scooter)
        print(f'Scooter {scooter.scooter_id[:8]} docked at {self.name}.')
        return True

    def release_scooter(self, scooter_id: str) -> bool:
        """Remove a scooter from dock for a rental."""
        for scooter in self._scooters:
            if scooter.scooter_id == scooter_id:
                self._scooters.remove(scooter)
                print(f'Scooter {scooter_id[:8]} released from {self.name}.')
                return True
        print(f'Scooter {scooter_id} not found at {self.name}.')
        return False

    def __repr__(self):
        return (f'Station({self.name}, capacity={self.capacity}, '
                f'docked={len(self._scooters)}, available={self.available_slots} slots)')

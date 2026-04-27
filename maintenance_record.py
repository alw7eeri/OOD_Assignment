# maintenance_record.py
# MaintenanceRecord class — tracks scooter faults from report to resolution
from datetime import datetime


class MaintenanceRecord:
    """Lifecycle record for a reported scooter fault."""

    def __init__(self, record_id: str, scooter, issue_description: str):
        self.record_id         = record_id
        self.scooter           = scooter
        self.issue_description = issue_description
        self.reported_at       = datetime.now()
        self.resolved_at       = None
        self.status            = 'open'    # open | in_progress | resolved

    def start_repair(self) -> None:
        """Technician begins working on the scooter."""
        self.status = 'in_progress'
        print(f'Maintenance {self.record_id[:8]} in progress.')

    def resolve(self, repair_notes: str) -> None:
        """Close the record; restore scooter to available status."""
        self.resolved_at = datetime.now()
        self.status      = 'resolved'
        self.scooter.update_status('available')
        print(f'Maintenance {self.record_id[:8]} resolved. Scooter restored.')
        print(f'Repair notes: {repair_notes}')

    def duration_hours(self) -> float:
        """Calculate how long the maintenance took (hours)."""
        if self.resolved_at is None:
            delta = datetime.now() - self.reported_at
        else:
            delta = self.resolved_at - self.reported_at
        return round(delta.total_seconds() / 3600, 2)

    def __repr__(self):
        return (f'MaintenanceRecord({self.record_id[:8]}, '
                f'scooter={self.scooter.scooter_id[:8]}, status={self.status})')

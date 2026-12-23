from objects.reservation_class import Reservation

class ReservationService:
    @classmethod
    def check_conflict(cls, device_id, start_date, end_date) -> bool:
        for reservation in Reservation.find_all():
            if reservation.device_id == device_id:
                if start_date < reservation.end_date and reservation.start_date < end_date:
                    return True
        return False
# OPD Token Allocation Engine

## Overview
This project implements a backend service for hospital OPD token allocation.
Doctors operate in fixed time slots with limited capacity. Tokens are generated
from multiple sources such as online booking, walk-ins, paid priority, follow-ups,
and emergency patients.

The system dynamically allocates tokens while handling cancellations,
no-shows, and emergency overrides.

---

## Token Priority Order
1. Emergency
2. Paid Priority
3. Follow-up
4. Online Booking
5. Walk-in

Lower number indicates higher priority.

---

## Slot Rules
- Each time slot has a hard capacity limit
- Emergency tokens can override slot capacity
- Cancelled or no-show tokens free up capacity

---

## API Endpoints
| Method | Endpoint | Description |
|------|--------|------------|
| POST | /doctor | Add a doctor |
| POST | /slot | Create a time slot |
| POST | /token/book | Book a token |
| POST | /token/cancel | Cancel a token |

---

## OPD Day Simulation
- 3 doctors with multiple slots
- Slot capacity: 2
- Online and walk-in bookings fill the slot
- Emergency patient added beyond capacity
- Cancellation frees up slot dynamically

---

## Edge Cases Handled
- Slot full
- Emergency insertion
- Token cancellation
- No-shows (treated as cancellation)

---

## Assumptions
- In-memory data storage used for simplicity
- Authentication and persistence not included
- Focus is on allocation logic and clarity

---

## Tech Stack
- Python
- Flask


import parlant.sdk as p
from datetime import datetime


@p.tool
async def get_upcoming_slots(
        context: p.ToolContext
) -> p.ToolResult:

    # Simulate fetching available times from a database or API

    return p.ToolResult(
        data=["Monday 10 AM", "Tuesday 2 PM", "Wednesday 1 PM"]
    )


@p.tool
async def get_later_slots(
        context: p.ToolContext
) -> p.ToolResult:

    # Simulate fetching later available times

    return p.ToolResult(
        data=["November 3, 11:30 AM", "November 12, 3 PM"]
    )


@p.tool
async def schedule_appointment(
        context: p.ToolContext,
        datetime: datetime
) -> p.ToolResult:

    # Simulate scheduling the appointment

    return p.ToolResult(
        data=f"Appointment scheduled for {datetime}"
    )
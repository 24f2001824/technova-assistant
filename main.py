from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import re
import json

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/execute")
def execute(q: str = Query(...)):

    # Ticket Status
    ticket_match = re.search(r"ticket (\d+)", q, re.IGNORECASE)
    if "status" in q.lower() and ticket_match:
        return {
            "name": "get_ticket_status",
            "arguments": json.dumps({
                "ticket_id": int(ticket_match.group(1))
            })
        }

    # Schedule Meeting
    meeting_match = re.search(
        r"on (\d{4}-\d{2}-\d{2}) at (\d{2}:\d{2}) in (.+)",
        q,
        re.IGNORECASE
    )
    if "schedule" in q.lower() and meeting_match:
        date, time, room = meeting_match.groups()
        return {
            "name": "schedule_meeting",
            "arguments": json.dumps({
                "date": date,
                "time": time,
                "meeting_room": room.strip(".")
            })
        }

    # Expense Balance
    expense_match = re.search(r"employee (\d+)", q, re.IGNORECASE)
    if "expense" in q.lower() and expense_match:
        return {
            "name": "get_expense_balance",
            "arguments": json.dumps({
                "employee_id": int(expense_match.group(1))
            })
        }

    # Performance Bonus
    bonus_match = re.search(r"employee (\d+) for (\d{4})", q, re.IGNORECASE)
    if "bonus" in q.lower() and bonus_match:
        emp_id, year = bonus_match.groups()
        return {
            "name": "calculate_performance_bonus",
            "arguments": json.dumps({
                "employee_id": int(emp_id),
                "current_year": int(year)
            })
        }

    # Office Issue
    issue_match = re.search(
        r"issue (\d+) for the (.+?) department",
        q,
        re.IGNORECASE
    )
    if "report" in q.lower() and issue_match:
        issue_code, department = issue_match.groups()
        return {
            "name": "report_office_issue",
            "arguments": json.dumps({
                "issue_code": int(issue_code),
                "department": department
            })
        }

    return JSONResponse(
        status_code=400,
        content={"error": "Query not recognized"}
    )
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="Klub budushchego (nu pochti uzhos)")
templates = Jinja2Templates(directory="templates")

events = [
    {
        "id": 1,
        "title": "Laboratoriya marsohodov",
        "direction": "Inzheneriya",
        "seats": 8,
        "status": "Открыта",
    },
    {
        "id": 2,
        "title": "Kosmicheskii kvest",
        "direction": "Igry",
        "seats": 0,
        "status": "Регистрация завершена",
    },
    {
        "id": 3,
        "title": "Sborka robota iz palok",
        "direction": "Robototekhnika",
        "seats": 5,
        "status": "Открыта",
    },
]


class Event(BaseModel):
    id: int
    title: str
    direction: str
    seats: int
    status: str


class EventCreate(BaseModel):
    title: str
    seats: int
    direction: str = "Raznoe"


@app.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"events": events},
    )


@app.post("/events")
def create_event_form(
    title: str = Form(...),
    direction: str = Form("Raznoe"),
    seats: int = Form(...),
):
    if seats > 0:
        status = "Открыта"
    else:
        status = "Регистрация завершена"

    new_event = {
        "id": len(events) + 1,
        "title": title,
        "direction": direction,
        "seats": seats,
        "status": status,
    }
    events.append(new_event)
    return RedirectResponse(url="/", status_code=303)


@app.get("/api/events", response_model=list[Event])
def get_events():
    return events


@app.get("/api/events/open", response_model=list[Event])
def get_open_events():
    return [event for event in events if event["status"] == "Открыта"]


@app.post("/api/events", response_model=Event, status_code=201)
def create_event_api(event: EventCreate):
    if event.seats > 0:
        status = "Открыта"
    else:
        status = "Регистрация завершена"

    new_event = {
        "id": len(events) + 1,
        "title": event.title,
        "direction": event.direction,
        "seats": event.seats,
        "status": status,
    }
    events.append(new_event)
    return new_event


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

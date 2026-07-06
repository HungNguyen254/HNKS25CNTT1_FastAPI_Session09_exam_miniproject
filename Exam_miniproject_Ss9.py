flights_db = [{"id": 1, "flight_number": "VN-213", "destination": "Da Nang", "available_seats": 45, "status": "scheduled"},
              {"id": 2, "flight_number": "VJ-122", "destination": "Phu Quoc", "available_seats": 12, "status": "scheduled"}]
from fastapi import FastAPI,HTTPException,Request,status,Query
from fastapi.responses import JSONResponse
from datetime import datetime
app = FastAPI()
@app.exception_handler(HTTPException)
def exception_handle(request : Request,status_code : int,error_detail : str,message:str):
    return JSONResponse(
        content={
            "status_code" : status_code,
            'message' : message,
            'Error' : error_detail,
            'data' : None,
            'Path' : request.url.path
        }
    )
@app.get('/flights')
def display_flight(status:str = None):
    filter_status_flight = []
    for i in flights_db:
        if status != None and status == i['status']:
            filter_status_flight.append(i)
    if status == None:
        return flights_db
    return filter_status_flight
@app.post('/flight/create',status_code=status.HTTP_201_CREATED)
def create_new_flight(flight_number : str = Query(...,min_length=5,max_length=10),destination: str = Query(...),available_seats : int = Query(...)):
    for i in flights_db:
        if flight_number == i['flight_number']:
            raise HTTPException(status_code=400,detail='ERR-AIR-01: Flight number conflict in current active schedule database')
    if available_seats < 1:
        raise HTTPException(status_code=400,detail='ERROR:AVAILABLE Seat must greater than 1 or equal than 1')
    new_flight = {'id' : len(flights_db) + 1,
        'flight_number' : flight_number,
        'destination' : destination,
        'available_seats' : available_seats,
        'status' : 'scheduled'
        }
    flights_db.append(new_flight)
    return {'Status_code' : '201','Message':'Khởi tạo chuyến bay thành công','data':new_flight}
@app.delete('/flight/{flight_id}')
def cancel_flight(flight_id: int):
    flag  = False
    for i in flight_id:
        if flight_id == i['id']:
            flag = True
            flights_db.remove(i)
            return {'status_code':200,'message':'Hủy chuyến bay thành công'}
    if flag == False:
        return {'status_code':404,'Message':'ERROR:flight not found'}       
        
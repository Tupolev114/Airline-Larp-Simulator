import random
import math
from datetime import datetime, time, date, timedelta,timezone
GAME_START_DATE = datetime.now(timezone.utc).date()
AIRPORTS = {
    "JFK": {"name": "John F. Kennedy International Airport", "country": "USA", "city": "New York", "code": "JFK", "latitude": 40.6413, "longitude": -73.7781, "runway_length_km": 4.42,"Base demand":0.7},
    "LAX": {"name": "Los Angeles International Airport", "country": "USA", "city": "Los Angeles", "code": "LAX", "latitude": 33.9416, "longitude": -118.4085, "runway_length_km": 3.94,"Base demand":0.7},
    "ORD": {"name": "O'Hare International Airport", "country": "USA", "city": "Chicago", "code": "ORD", "latitude": 41.9742, "longitude": -87.9073, "runway_length_km": 3.96,"Base demand":0.7},
    "ATL": {"name": "Hartsfield-Jackson Atlanta International Airport", "country": "USA", "city": "Atlanta", "code": "ATL", "latitude": 33.6407, "longitude": -84.4277, "runway_length_km": 3.78,"Base demand":0.7},
    "DFW": {"name": "Dallas/Fort Worth International Airport", "country": "USA", "city": "Dallas/Fort Worth", "code": "DFW", "latitude": 32.8998, "longitude": -97.0403, "runway_length_km": 4.08,"Base demand":0.7},
    "DEN": {"name": "Denver International Airport", "country": "USA", "city": "Denver", "code": "DEN", "latitude": 39.8561, "longitude": -104.6737, "runway_length_km": 4.88,"Base demand":0.7},
    "SEA": {"name": "Seattle-Tacoma International Airport", "country": "USA", "city": "Seattle", "code": "SEA", "latitude": 47.4502, "longitude": -122.3088, "runway_length_km": 3.63,"Base demand":0.7},
    "HNL": {"name": "Daniel K. Inouye International Airport", "country": "USA", "city": "Honolulu", "code": "HNL", "latitude": 21.3187, "longitude": -157.9225, "runway_length_km": 3.77,"Base demand":0.7},
    "MIA": {"name": "Miami International Airport", "country": "USA", "city": "Miami", "code": "MIA", "latitude": 25.7959, "longitude": -80.2870, "runway_length_km": 3.97,"Base demand":0.7},
    "MCO": {"name": "Orlando International Airport", "country": "USA", "city": "Orlando", "code": "MCO", "latitude": 28.4312, "longitude": -81.3081, "runway_length_km": 3.66,"Base demand":0.7},
    "RDU": {"name": "Raleigh-Durham International Airport", "country": "USA", "city": "Raleigh/Durham", "code": "RDU", "latitude": 35.8801, "longitude": -78.7880, "runway_length_km": 3.05,"Base demand":0.6},
    # Add more airports as needed
}






class Aircraft:
    def __init__(self, type, range, value, registration, dest, origin,flights,status,delivery_time,wait_time,cruise_speed,fuelPerKM,seats,location = None,flight_hours = 0,flight_cycles = 0):
            self.type = type
            self.range = range
            self.value = value
            self.registration = registration

            self.dest = dest
            self.origin = origin
            self.flights = flights
            self.status = status
            self.delivery_time = delivery_time
            self.wait_time = wait_time
            self.cruise_speed = cruise_speed
            self.fuelPerKM = fuelPerKM
            self.seats = seats
            self.location = location
            self.flight_hours = flight_hours
            self.flight_cycles = flight_cycles
    def fly(self,origin, destination):
         #fly an aircraft by setting its origin and destination and changing status if not already flying
         if not(self.status == "flying"):
            self.status == "flying"
            
            self.origin = origin
            self.destination = destination
            self.location = "En route"
            print("flying " + self.registration)
    def deliver(self,shipment_time):
        # Compute the arrival time based on shipment time and check if it is delivered
        arrival_time = shipment_time + timedelta(hours=self.wait_time)
        if datetime.now() >= arrival_time:
            self.status = "delivered"
            self.origin = self.dest
            self.dest = None
            self.delivery_time = None
        


# List of aircraft available for purchase in the market, with their type, range, value, and wait time for delivery
AIRCRAFT_MARKET = {"A320-200": Aircraft("A320-200",3900,101000000,None,None,None,None,None,None,2,870,3.0,200,None,0,0),
                   "B737-800": Aircraft("B737-800",3760,106000000,None,None,None,None,None,None,2,835,3.0,200,None,0,0),
                   "B787-9":Aircraft("B787-9",10464,292000000,None,None,None,None,None,None,10,903,8.78,300,None,0,0)}

class Player:
    def __init__(self,name, money, aircraft,fuel,routes,country_code,demand, base_airport=None,callsign = None):
        self.name = name
        self.money = money
        self.aircraft = aircraft
        self.base_airport = base_airport
        self.fuel = fuel
        self.routes = routes
        self.country_code = country_code
        self.callsign = callsign
    def buy_aircraft(self, aircraft_type, amount):
                if int(self.money) < int(AIRCRAFT_MARKET[aircraft_type].value * amount):
                    print("You do not have enough money to buy that many aircraft.")
                    
                else:
                    print("Buying " + str(amount) + " " + aircraft_type)
                
                    for aircraft in range(amount):
                        # Register each aircraft with a semi-consistent registration number based on the country code and the number of aircraft already owned
                        if aircraft + len(self.aircraft) < 10:
                            leading_digits = "000"
                        elif aircraft + len(self.aircraft) < 100:
                            leading_digits = "00"
                        elif aircraft + len(self.aircraft) < 1000:
                            leading_digits = "0"
                        else:
                            leading_digits = ""

                        AIRCRAFT_MARKET[aircraft_type].registration = self.country_code + leading_digits +  str(aircraft + len(self.aircraft))
                        # Save player's aircraft as a dictinary with the registration number as the key and the aircraft object as the value, and set delivery time and status
                        self.aircraft[AIRCRAFT_MARKET[aircraft_type].registration] = AIRCRAFT_MARKET[aircraft_type]
                        self.aircraft[AIRCRAFT_MARKET[aircraft_type].registration].delivery_time = datetime.now() + timedelta(minutes=self.aircraft[AIRCRAFT_MARKET[aircraft_type].registration].wait_time)
                        self.aircraft[AIRCRAFT_MARKET[aircraft_type].registration].status = "delivering"
                        self.money -= AIRCRAFT_MARKET[aircraft_type].value
                        
                  

    def create_route(self,aircraft_type,airport1, airport2, ticket_price,demand,daily_flights = 1,departure_time = '',):
        R = 6371.0
        dlat = abs(math.radians(AIRPORTS[airport1]["latitude"])-math.radians(AIRPORTS[airport2]["latitude"]))
        dlon = abs(math.radians(AIRPORTS[airport1]["longitude"])-math.radians(AIRPORTS[airport2]["longitude"]))
        a = math.sin(dlat / 2)**2 + math.cos(math.radians(AIRPORTS[airport1]["latitude"])) * math.cos(math.radians(AIRPORTS[airport2]["latitude"])) * math.sin(dlon / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        distance = R * c
        if distance <= AIRCRAFT_MARKET[aircraft_type].range * 0.85:
        
            arrival_time = departure_time + timedelta(hours = ((distance/AIRCRAFT_MARKET[aircraft_type].cruise_speed + 0.5) ),minutes = ((distance/AIRCRAFT_MARKET[aircraft_type].cruise_speed)) )
            
        
            hours = arrival_time.hour
            minute = arrival_time.minute
            formatted = '{:02d}'.format(minute)
            print(f"you will arrive at: {hours}:{formatted}")
            fuel_needed = distance *(AIRCRAFT_MARKET[aircraft_type].fuelPerKM)
            route_number = len(self.routes) + 1
            revenue = float(ticket_price) * demand * AIRCRAFT_MARKET[aircraft_type].seats
            print("Revenue of: " + str(revenue))
            self.routes[route_number] = {"Aircraft": aircraft_type,"Departure airport":airport1 ,"Arrival airport": airport2, "Depart" : departure_time, "Arrive" : arrival_time,
            "Fuel Needed": fuel_needed,"Assignment":None,"revenue": float(ticket_price) * demand * AIRCRAFT_MARKET[aircraft_type].seats, "Daily flights": daily_flights, "flights_today":0,
            "Flight time": distance/AIRCRAFT_MARKET[aircraft_type].cruise_speed, "Actual departure": None, "Actual arrival": None



        
         }
            print("route created.")
        else:
             print("This aircraft doesn't have enough range")
    def modify(self,route_number, departure_time2):
                        aircraft_type = self.routes[route_number]["Aircraft"]
                        airport1 = self.routes[route_number]["Departure airport"]
                        airport2 = self.routes[route_number]["Arrival airport"]
                        R = 6371.0
                        dlat = abs(math.radians(AIRPORTS[airport1]["latitude"])-math.radians(AIRPORTS[airport2]["latitude"]))
                        dlon = abs(math.radians(AIRPORTS[airport1]["longitude"])-math.radians(AIRPORTS[airport2]["longitude"]))
                        a = math.sin(dlat / 2)**2 + math.cos(math.radians(AIRPORTS[airport1]["latitude"])) * math.cos(math.radians(AIRPORTS[airport2]["latitude"])) * math.sin(dlon / 2)**2
                        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
                        distance = R * c
                        arrival_time = departure_time2 + timedelta(hours = ((distance/AIRCRAFT_MARKET[aircraft_type].cruise_speed + 0.5) ),minutes = ((distance/AIRCRAFT_MARKET[aircraft_type].cruise_speed)) )
                        self.routes[route_number]["Depart"] = departure_time2
                        self.routes[route_number]["Arrive"] = arrival_time
                        print("departure time changed.")
                        
        





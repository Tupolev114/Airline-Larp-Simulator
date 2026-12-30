
from pathlib import Path
import tkinter
import random
import os
import traceback
import sys
import json
from datetime import datetime, time, date, timedelta, timezone
from AirlineGame import AIRPORTS, Player, Aircraft, AIRCRAFT_MARKET
GAME_START_DATE = datetime.now(timezone.utc).date()
print(str(datetime.now()))
print(str(GAME_START_DATE))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVEFILE = os.path.join(BASE_DIR, "gamefile.json")

FUEL_PRICE = 0
# print("Working dir:", os.getcwd())
# print("Script dir :", Path(__file__).resolve().parent)
# print("Looking for:", repr(SAVEFILE))
# print("Current fuel price: $", str(FUEL_PRICE), "per kg")
# print("Files in folder:", os.listdir(Path(__file__).resolve().parent))
try:
    # access game data and load it
    with open(SAVEFILE, "r") as gamefile:
        game_data = json.load(gamefile)
        airline_name = game_data["airline_name"]
        money = game_data["money"]
        # Load aircraft as a dictionary of Aircraft objects
        aircraft = {i["Registration"]:
                    Aircraft(i["Type"],
                             i["Range"],
                             i["Value"],
                             i["Registration"],
                             i["Destination"],
                             i["Origin"],
                             i["flights"],
                             i["Status"],
                             i["Delivery Time"],
                             i["Wait Time"],
                             i["Cruise Speed"],
                             i["Fuel Burn"],
                             i["Seats"],
                             i["Location"],
                             i["Flight Hours"],
                             i["Flight Cycles"]
                          
                             
                             )
                    for i in game_data["aircraft"]}
        updated_money = game_data["money"]
        updated_fuel = game_data["fuel"]
        
        fuel = game_data["fuel"]
        routes = game_data["routes"]
        country_code = game_data["country_code"]
        base_airport = game_data["base_airport"] if "base_airport" in game_data else None
        callsign = game_data["callsign"]
        Larper = Player(airline_name, updated_money, aircraft,
                        fuel, routes, country_code, game_data["demand"],base_airport, callsign)
        diff = (datetime.now() - datetime.fromisoformat(game_data["last on"]))/timedelta(hours = 1)
        if diff >= 1:
            FUEL_PRICE = round(random.uniform(1.10, 3.30), 2)
        else:
            FUEL_PRICE = game_data["last fuel price"]
        # Deliver new aircraft if their delivery time has passed
        for i in aircraft:
            # For each aircraft, deliver them if their delivery time has passed
            if aircraft[i].delivery_time:
                aircraft[i].deliver(datetime.fromisoformat(aircraft[i].delivery_time) if type(
                    aircraft[i].delivery_time) == str else aircraft[i].delivery_time)
        # Check every route and check for departures and arrivals


        # Print out player's current stats as a welcome
        print("*IMPORTANT: all measurements will be in metric system with kg for fuel, and km for distance. Time will be in military time.*")
        print("** In Memory Of Eastern Airlines (1926 - 1991)**")
        print("------------------------------------------------")
        print("Welcome back!")
        print("Current fuel price: $", str(FUEL_PRICE), "per kg")
        print("Airline Name: " + Larper.name)
        print("Callsign: " + Larper.callsign)
        print("Money: " + str(Larper.money))
        print("Aircraft: " + str(len(Larper.aircraft)))

        # for i in Larper.aircraft:
        # For all not delivered aircraft, print out their ETA, else, just show their status
        # ETA = datetime.fromisoformat(Larper.aircraft[i].delivery_time) + timedelta(hours=Larper.aircraft[i].wait_time) if type(Larper.aircraft[i].delivery_time) == str else Larper.aircraft[i].delivery_time + timedelta(hours=Larper.aircraft[i].wait_time)
        # print("Registration: " + i + ", Type: " + Larper.aircraft[i].type + ", Status: Pending Delivery on " + str(ETA) if Larper.aircraft[i].status == "delivering" else ", Status: " + Larper.aircraft[i].status)
        print("Fuel: " + str(Larper.fuel))
        print("Routes: ")

        for route in Larper.routes:
            print(route+":" +
                  Larper.routes[route]["Departure airport"]+"-"+Larper.routes[route]["Arrival airport"])
        print("Base Airport: " + str(Larper.base_airport)
              if Larper.base_airport else "Base Airport: Not Set")
        Larper.base_airport = Larper.base_airport if Larper.base_airport else input(
            "Enter base airport")
        gamefile.close()
except FileNotFoundError:
    print("no record")

    # Create new user if no game data is found
    airline_name = input("enter airline name: ")
    base_airport = input("Enter your base airport code (e.g. JFK, LAX): ")
    while base_airport not in AIRPORTS:
        print("That airport is not available.")
        base_airport = input("Enter your base airport code (e.g. JFK, LAX): ")
    callsign = input("Enter a callsign: ")

    Larper = Player(airline_name, 500000000, {}, 500000,
                    {}, "N", base_airport, callsign)


Playing = True

while Playing:
    for route in Larper.routes:

            # converts the times from the stored ISO format
            Larper.routes[route]["Depart"] = datetime.fromisoformat(Larper.routes[route]["Depart"]) if type(
                Larper.routes[route]["Depart"]) == str else Larper.routes[route]["Depart"]
            Larper.routes[route]["Arrive"] = datetime.fromisoformat(Larper.routes[route]["Arrive"]) if type(
                Larper.routes[route]["Arrive"]) == str else Larper.routes[route]["Arrive"]
            ft = hours = Larper.routes[route]["Arrive"] - Larper.routes[route]["Depart"]
            
            ft = ft/timedelta(hours = 1)

            # Replace all the year, date, and day values with the current ones rather than 1/1/1900, which it will default to
            today = date.today()
            tomorrow = date.today() + timedelta(days=1)
            


            last_on = datetime.fromisoformat(game_data["last on"]).day

            if last_on != today.day:
                
                Larper.routes[route]["flights_today"] = 0
            # Check if any departure time has passed
            if datetime.now() >= Larper.routes[route]["Depart"] and Larper.routes[route]["Fuel Needed"] <= game_data["fuel"] and Larper.routes[route]["flights_today"] < Larper.routes[route]["Daily flights"]:
                print(
                    f"yes, route {route}, which departs at {Larper.routes[route]["Depart"]}. It is now {datetime.now()}")
                # If a route's departure time has passed, check if it has a valid assignment, if not , run the code right below
                if not Larper.routes[route]["Assignment"] or type(Larper.routes[route]["Assignment"]) != str:
                    print(
                        f"route {route} assignment is {Larper.routes[route]["Assignment"]}")
                    for plane in Larper.aircraft:
                        # Check every plane to find one that is currently available to serve, this means it is not currently flying and it is currently at the departure airport
                        if Larper.aircraft[plane].type == Larper.routes[route]["Aircraft"] and Larper.aircraft[plane].location == Larper.routes[route]["Departure airport"] and Larper.aircraft[plane].status == "Available":
                            for flight in range(len(Larper.aircraft[plane].flights)):
                                depart = datetime.fromisoformat(
                                    Larper.aircraft[plane].flights[flight][str(flight+1)]["Depart"])
                                arrive = datetime.fromisoformat(
                                    Larper.aircraft[plane].flights[flight][str(flight+1)]["Arrive"])
                                # Make sure the flight departure does not intersect with a previous flgiht
                                if Larper.routes[route]["Depart"] >= depart + timedelta(minutes=45) and Larper.routes[route]["Depart"] >= arrive + timedelta(minutes=45):

                                    # If the departure time coincides with another flight, that aircraft is not available for this route, otherwise, it is
                                    break
                            # If the following code ran with a break, that means that aircraft had another flight, if it didn't, then this plane can be assigned
                            else:
                                # assign the route by flying the plane, appending the route to the aircraft's flgihts, and updating revenue and fuel values
                                print(f"{plane} can serve route {route}")
                                Larper.routes[route]["Assignment"] = plane
                                Larper.aircraft[plane].flights.append(
                                    Larper.routes[route])
                                Larper.aircraft[plane].fly(
                                    Larper.routes[route]["Departure airport"], Larper.routes[route]["Arrival airport"])
                                Larper.aircraft[plane].status = "flying"
                                print(Larper.aircraft[plane].registration +
                                      " Status:" + Larper.aircraft[plane].status)
                                Larper.routes[route]["flights_today"] += 1
                                updated_money += Larper.routes[route]["revenue"]
                                game_data["fuel"] -= Larper.routes[route]["Fuel Needed"]
            else:
                if not Larper.routes[route]["Fuel Needed"] <= game_data["fuel"] and Larper.routes[route]["flights_today"]:
                    print("DELAY reason: Not enough fuel")
                
                                

      
            # Arrival check
            if datetime.now() >= Larper.routes[route]["Arrive"]:
                print(
                    f"{Larper.routes[route]["Assignment"]} served {route} and arrived at {Larper.routes[route]["Arrive"]}")

                # if there was an assignment, change the assignment aircraft status to available, set the location of that aircraft to the arriavl airport
                if Larper.routes[route]["Assignment"]:

                    print("Deassign")

                   
                  
                    Larper.aircraft[Larper.routes[route]
                         ["Assignment"]].flight_hours += ft
                    Larper.aircraft[Larper.routes[route]
                                                     ["Assignment"]].flight_cycles += 1
                    Larper.aircraft[Larper.routes[route]
                             ["Assignment"]].status = "Available"
                    Larper.aircraft[Larper.routes[route]["Assignment"]
                             ].location = Larper.routes[route]["Arrival airport"]
                    if Larper.aircraft[Larper.routes[route]["Assignment"]].flights:
                        Larper.aircraft[Larper.routes[route]
                                 ["Assignment"]].flights.pop(0)
                    Larper.routes[route]["Assignment"] = None
            if Larper.routes[route]["Assignment"] == None:
                Larper.routes[route]["Depart"] = Larper.routes[route]["Depart"].replace(
                    year=today.year,
                    month=today.month,
                    day=today.day,)
            
                Larper.routes[route]["Arrive"] = Larper.routes[route]["Arrive"].replace(
                        year=today.year,
                        month=today.month,
                        day=today.day,)  
                if abs((Larper.routes[route]["Arrive"] - Larper.routes[route]["Depart"])/timedelta(hours=1))!= ft:
            
                    Larper.routes[route]["Arrive"]= Larper.routes[route]["Arrive"].replace(
                        year=tomorrow.year,
                        month=tomorrow.month,
                        day=tomorrow.day,)



    # prompt user for a command
    action = input(
        "What would you like to do? (buy/view/exit/create route/modify route): ")
    if action == "buy":
        plane_or_fuel = input("would you like to buy aircraft or fuel?")
        while plane_or_fuel.lower() != "plane" and plane_or_fuel != "fuel":
            plane_or_fuel = input(
                "Please enter 'plane' to buy aircraft or 'fuel' to buy fuel. ")
        if plane_or_fuel == "plane":
            aircraft_choice = input("Which aircraft would you like to buy?  ")
            while aircraft_choice not in AIRCRAFT_MARKET:
                # input validation to ensure the user selects an aircraft that is available in the market
                print("That aircraft is not available.")
                aircraft_choice = input(
                    "Which aircraft would you like to buy?  ")
            # Show user the cost and range of the aircraft they selected
            print("The " + aircraft_choice + " costs " + str(AIRCRAFT_MARKET[aircraft_choice].value) + " and has a range of " + str(AIRCRAFT_MARKET[aircraft_choice].range) +
                  " miles. It burns", str(AIRCRAFT_MARKET[aircraft_choice].fuelPerKM) + "kg of fuel per km")
            amount = int(
                input("How many would you like to buy? If you don't want to buy, enter 0.  "))
            if amount == 0:
                print("No aircraft purchased.")
            # show user the purchase was successful
            Larper.buy_aircraft(aircraft_choice, amount)
            print("Bought " + str(amount) + " " + aircraft_choice)
        elif plane_or_fuel == "fuel":
            print(
                f'Current fuel price is{FUEL_PRICE} per kg. You have ${Larper.money}')
            A = float(input("How much fuel(in kg) to buy?"))
            confirm = input(
                f"Are you sure you want to buy {A} kgs of fuel for ${FUEL_PRICE * A}(Y/N)?")
            if confirm.lower() == "y":
                Larper.fuel += A
                Larper.money -= (A * FUEL_PRICE)
                print(f"Current balance: {Larper.money}")
            else:
                print("Purchase cancelled.")

    elif action == "view":
        # Show current user statistics, including airline name, money, aircraft owned, fuel, and routes
        print(Larper.name)
        print("Money:" + str(Larper.money))
        print("Aircraft: ")
        for i in Larper.aircraft:

            print(i + " - Type: " + Larper.aircraft[i].type + ", Status: " + Larper.aircraft[i].status +
                  ", Cruise Speed: " + str(Larper.aircraft[i].cruise_speed) + "kph " + "Location: " + Larper.aircraft[i].location + " Flight hours: " + str(Larper.aircraft[i].flight_hours)
                  + " Flight Cycles: " + str(Larper.aircraft[i].flight_cycles))

            if len(Larper.aircraft[i].flights) > 0:
                print(
                    f"Flying {Larper.aircraft[i].flights[0]["Departure airport"]} to {Larper.aircraft[i].flights[0]["Arrival airport"]}")
                if type(Larper.aircraft[i].flights[0]["Arrive"]) == str:
                
                    print(f"Arriving in {str(datetime.fromisoformat(Larper.aircraft[i].flights[0]["Arrive"]) - datetime.now())}")
                else:
                    print(f"Arriving in {str(Larper.aircraft[i].flights[0]["Arrive"] - datetime.now())}")
            print("------------------")
        print("Fuel: " + str(Larper.fuel))

        for route in Larper.routes:
            print(str(route)+":" +
                  Larper.routes[route]["Departure airport"]+"-"+Larper.routes[route]["Arrival airport"] +
                  " Departs at " + str(Larper.routes[route]["Depart"]) +
                  " Arrives at " + str(Larper.routes[route]["Arrive"]) +
                  " flights today: " + str(Larper.routes[route]["flights_today"]))

    elif action == "create route":
        # Create route
        aircraft_choice = input("Enter aircraft to serve the route: ")
        aircraft_in_inventory = False
        while aircraft_in_inventory == False:
            for i in Larper.aircraft:
                if Larper.aircraft[i].type == aircraft_choice:
                    aircraft_in_inventory = True
            if aircraft_in_inventory == False:
                print("That aircraft is not in your fleet")
                aircraft_choice = input("Enter aircraft to serve the route: ")
        origin_airport = input("Enter an origin airport: ")
        while origin_airport not in AIRPORTS:
            print("that airport doesn't exist")
            origin_airport = input("Enter an origin airport: ")
        destination = input("Enter a destination airport: ")
        while destination not in AIRPORTS:
            print("that airport doesn't exist")
            destination = input("Enter a destination airport")
        demand = (origin_airport["Base demand"] + destination["Base demand"])/2
        C = input(f"You will initially fill {demand * 100}% of the seats, continue?(Y/N)")
        if C.lower() == "Y":

            departure_time = datetime.strptime(
                input("Enter a departure time: "), "%H:%M").time()
            ticket_cost = input("Enter a ticket price per person: ")
            two_way = input("Two way route(Y/N)?")
            while two_way.upper() != "Y" or two_way.upper != "N":
                two_way = input("Two way route(Y/N)?")
            
            if two_way.upper() == "Y":
                departure_2 = datetime.strptime(
                    (input("Enter Departure time: ")), "%H:%M").time()
                departure_2 = datetime.combine(GAME_START_DATE, departure_2)
                Larper.create_route(aircraft_choice, destination,
                                    origin_airport, ticket_cost, departure_2,demand = demand)
            departure_time = datetime.combine(GAME_START_DATE, departure_time)

            Larper.create_route(aircraft_choice, origin_airport,
                                destination, ticket_cost, departure_time,demand = demand)
        
    elif action == "modify":
        attribute = input(
            "enter attribute to modify(cost/departure time/two way)")
        modified = input("Enter route number to modify: ")
        if attribute == "cost":
            new_cost = input(f"What is your new ticket fare? Just choose the original one {Larper.routes[modified]["revenue"]/(0.7 * AIRCRAFT_MARKET[Larper.routes[modified]["Aircraft"]].seats):.2f} if you don't want to change. ")
            Larper.routes[modified]["revenue"] = float(
                new_cost) * 0.7 * AIRCRAFT_MARKET[Larper.routes[modified]["Aircraft"]].seats
        elif attribute == "departure time":

            new_time = datetime.strptime(
                input("Enter the new departure time: "), "%H:%M").time()
            new_time = datetime.combine(GAME_START_DATE, new_time)
            #Larper.modify(modified, new_time)
        elif attribute == "two way":
            origin = Larper.routes[modified]["Arrival airport"]
            arrive_at = Larper.routes[modified]["Departure airport"]
            departure_2 = datetime.strptime(
                (input("Enter Departure time: ")), "%H:%M").time()
            departure_2 = datetime.combine(GAME_START_DATE, departure_2)
            ticket_cost = Larper.routes[modified]["revenue"]/(
                0.7 * AIRCRAFT_MARKET[Larper.routes[modified]["Aircraft"]].seats)
            Larper.create_route(
                Larper.routes[modified]["Aircraft"], origin, arrive_at, ticket_cost, departure_2)

    elif action == "exit":
        last_log_on = datetime.now().isoformat()
        # Save the game state to a JSON file and exit the game
        # Must save fleet as a list of dictionaries to be JSON serializable
        fleet = [{"Registration": i,
                  "Type": Larper.aircraft[i].type,
                  "Value": Larper.aircraft[i].value,
                  "flights": Larper.aircraft[i].flights if Larper.aircraft[i].flights else [],
                  "Range": Larper.aircraft[i].range,
                  "Status": Larper.aircraft[i].status,
                  "Flight Hours": Larper.aircraft[i].flight_hours,
                  "Flight Cycles": Larper.aircraft[i].flight_cycles,
                  "Origin": Larper.aircraft[i].origin,
                  "Destination": Larper.aircraft[i].dest,
                  "Delivery Time": Larper.aircraft[i].delivery_time.isoformat() if type(Larper.aircraft[i].delivery_time) != str and Larper.aircraft[i].delivery_time else Larper.aircraft[i].delivery_time,
                  "Wait Time": Larper.aircraft[i].wait_time,
                  "Cruise Speed": Larper.aircraft[i].cruise_speed,
                  "Fuel Burn": Larper.aircraft[i].fuelPerKM,
                  "Seats": Larper.aircraft[i].seats,
                  "Location": Larper.aircraft[i].location}

                 for i in Larper.aircraft]

        for route in Larper.routes:
            Larper.routes[route]["Depart"] = Larper.routes[route]["Depart"].isoformat()
            Larper.routes[route]["Arrive"] = Larper.routes[route]["Arrive"].isoformat()

        # open gamefile.json in write mode and dump the current game state into it
        gamefile = open("gamefile.json", "w")

        game_state = {
            "airline_name": Larper.name,
            "money": Larper.money,
            "aircraft": fleet,
            "fuel": Larper.fuel,
            "routes": Larper.routes,
            "country_code": Larper.country_code,
            "base_airport": Larper.base_airport,
            "callsign": Larper.callsign,
            "last on": last_log_on,
            "last fuel price": FUEL_PRICE
        }
        # prevent data corruption

        try:
            with open("gamefile.json", "w") as gamefile:
                with open("gamefile.json.tmp", "w") as f:
                    json.dump(game_state, f)
                    print("dumped")

                    json.dump(game_state, gamefile)
                    f.close()

                gamefile.close()
                Playing = False

        except Exception as e:

            print("Save failed:", e)

            # Actually exit the game loop if there are no errors
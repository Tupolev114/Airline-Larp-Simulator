
from datetime import datetime, time, date, timedelta,timezone
from AirlineGame import AIRPORTS, Player, Aircraft, AIRCRAFT_MARKET
GAME_START_DATE = datetime.now(timezone.utc).date()
import json
import sys
import traceback
try:
    #access game data and load it
    with open("gamefile.json", "r") as gamefile:
        game_data = json.load(gamefile)
        airline_name = game_data["airline_name"]
        money = game_data["money"]
        # Load aircraft as a dictionary of Aircraft objects
        aircraft = {i["Registration"]:
                     Aircraft(i["Type"],
                              i["Range"],
                              i["Value"],
                              i["Registration"],
                              i["Wear"],
                              i["Destination"],
                              i["Origin"],
                              i["flights"],
                              i["Status"],
                            i["Delivery Time"],
                              i["Wait Time"],
                              i["Cruise Speed"],
                              i["Fuel Burn"],
                              i["Seats"]
                              )
                              for i in game_data["aircraft"]}
        for route in game_data["routes"]:
            game_data["routes"][route]["Depart"] = datetime.fromisoformat(game_data["routes"][route]["Depart"]) if type(game_data["routes"][route]["Depart"]) == str else game_data["routes"]["Depart"]
            game_data["routes"][route]["Arrive"] = datetime.fromisoformat(game_data["routes"][route]["Arrive"]) if type(game_data["routes"][route]["Arrive"]) == str else game_data["routes"][route]["Arrive"]
            today = date.today()
            game_data["routes"][route]["Depart"]= game_data["routes"][route]["Depart"].replace(
            year=today.year,
            month=today.month,
                day=today.day,)
            if not game_data["routes"][route]["Assignment"]:
                print("assign")
                for plane in aircraft:
                    if aircraft[plane].type == game_data["routes"][route]["Aircraft"] and (game_data["routes"][route]["Assignment"]):
                        print(plane)
                        game_data["routes"][route]["Assignment"] = aircraft[plane].registration
                        
                        if not aircraft[plane].flights:
                            aircraft[plane].flights = []
                        aircraft[plane].flights.append(game_data["routes"][route])
                        game_data["routes"][route]["Assignment"] = aircraft[plane]
                        break
                      
            else:
                if datetime.now() > game_data["routes"][route]["Depart"]:
                    
                    if game_data["fuel"] >= game_data['routes'][route]["Fuel Needed"]:
                        game_data['fuel'] -= game_data['routes'][route]["Fuel Needed"]
                        money +=  game_data["routes"][route]["revenue"]
                        
                        aircraft[game_data["routes"][route]["Assignment"]].fly(game_data["routes"][route]["Departure airport"],game_data["routes"][route]["Arrival airport"])
                    else:
                        print(f'You do not have enough fuel for this flight: {game_data["routes"][route]}')
                
            # TODO: After properly setting dates: if the current time is between the departure and arrival time, 
            # find the first available aircraft of the correct type to serve the route. if an aircraft has not be assigned yet


        
               
        fuel = game_data["fuel"]
        routes = game_data["routes"]
        country_code = game_data["country_code"]
        base_airport = game_data["base_airport"] if "base_airport" in game_data else None
        callsign = game_data["callsign"]
        # Deliver new aircraft if their delivery time has passed
        for i in aircraft:
            # For each aircraft, deliver them if their delivery time has passed
            if aircraft[i].delivery_time:
                aircraft[i].deliver(datetime.fromisoformat(aircraft[i].delivery_time) if type(aircraft[i].delivery_time) == str else aircraft[i].delivery_time)
        Larper = Player(airline_name, money, aircraft, fuel, routes, country_code, base_airport,callsign)
        # Print out player's current stats as a welcome
        print("** In Memory Of Eastern Airlines (1926 - 1991)**")
        print("------------------------------------------------")
        print("Welcome back!")
        print("Airline Name: " + Larper.name)
        print("Callsign: " + Larper.callsign)
        print("Money: " + str(Larper.money))
        print("Aircraft: " + str(len(Larper.aircraft)))


        #for i in Larper.aircraft:
            # For all not delivered aircraft, print out their ETA, else, just show their status
           # ETA = datetime.fromisoformat(Larper.aircraft[i].delivery_time) + timedelta(hours=Larper.aircraft[i].wait_time) if type(Larper.aircraft[i].delivery_time) == str else Larper.aircraft[i].delivery_time + timedelta(hours=Larper.aircraft[i].wait_time)
           # print("Registration: " + i + ", Type: " + Larper.aircraft[i].type + ", Status: Pending Delivery on " + str(ETA) if Larper.aircraft[i].status == "delivering" else ", Status: " + Larper.aircraft[i].status)
        print("Fuel: " + str(Larper.fuel))
        print("Routes: " + str(Larper.routes))
        print("Base Airport: " + str(Larper.base_airport) if Larper.base_airport else "Base Airport: Not Set")
        Larper.base_airport = Larper.base_airport if Larper.base_airport else input("Enter base airport")
        gamefile.close()
except (FileNotFoundError, ValueError):
    # Create new user if no game data is found
    airline_name = input("enter airline name: ")
    base_airport = input("Enter your base airport code (e.g. JFK, LAX): ")
    while base_airport not in AIRPORTS:
        print("That airport is not available.")
        base_airport = input("Enter your base airport code (e.g. JFK, LAX): ")
    callsign = input("Enter a callsign: ")
        
    Larper = Player(airline_name,500000000,{},500000,{},"N",base_airport,callsign)


Playing = True

while Playing:

    # prompt user for a command
    action = input("What would you like to do? (buy/view/exit/create route/modify route): ")
    if action == "buy":
        aircraft_choice = input("Which aircraft would you like to buy?  ")
        while aircraft_choice not in AIRCRAFT_MARKET:
            # input validation to ensure the user selects an aircraft that is available in the market
            print("That aircraft is not available.")
            aircraft_choice = input("Which aircraft would you like to buy?  ")
        # Show user the cost and range of the aircraft they selected
        print("The " + aircraft_choice + " costs " + str(AIRCRAFT_MARKET[aircraft_choice].value) + " and has a range of " + str(AIRCRAFT_MARKET[aircraft_choice].range) + 
              " miles. It burns",str(AIRCRAFT_MARKET[aircraft_choice].fuelPerKM) + "kg of fuel per km" )
        amount = int(input("How many would you like to buy? If you don't want to buy, enter 0.  "))
        if amount == 0:
            print("No aircraft purchased.")
        # show user the purchase was successful
        Larper.buy_aircraft(aircraft_choice, amount)
        print("Bought " + str(amount) + " " + aircraft_choice)
    elif action == "view":
        # Show current user statistics, including airline name, money, aircraft owned, fuel, and routes
        print(Larper.name)
        print("Money:" + str(Larper.money))
        print("Aircraft: " )
        for i in Larper.aircraft:
            print(i + " - Type: " + Larper.aircraft[i].type + ", Status: " + Larper.aircraft[i].status + ", Cruise Speed: " + str(Larper.aircraft[i].cruise_speed) + "kph")
    
        print("Fuel: " + str(Larper.fuel))
        print("Routes: " + str(Larper.routes))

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
        departure_time = datetime.strptime(input("Enter a departure time: "),"%H:%M").time()
        ticket_cost = input("Enter a ticket price per person: ")
        
        departure_time = datetime.combine(GAME_START_DATE, departure_time)
        
         


     
        Larper.create_route(aircraft_choice,origin_airport,destination,ticket_cost,departure_time)
        print("route created.")
    elif action == "modify":
        modified = input("Enter route number to modify: ")
        new_cost = input("What is your new ticket fare? Just choose the original one if you don't want to change. ")
        Larper.routes[modified]["revenue"] = float(new_cost) * 0.7 * AIRCRAFT_MARKET[Larper.routes[modified]["Aircraft"]].seats
    elif action == "exit":
        last_log_on = datetime.now().isoformat()
        # Save the game state to a JSON file and exit the game
        # Must save fleet as a list of dictionaries to be JSON serializable
        fleet = [{"Registration":i, 
                      "Type": Larper.aircraft[i].type, 
                      "Value": Larper.aircraft[i].value, 
                      "flights": Larper.aircraft[i].flights,
                      "Range": Larper.aircraft[i].range,
                      "Status": Larper.aircraft[i].status,
                      "Wear": Larper.aircraft[i].wear,
                      "Origin": Larper.aircraft[i].origin,
                      "Destination": Larper.aircraft[i].dest,
                      "Delivery Time": Larper.aircraft[i].delivery_time.isoformat() if type(Larper.aircraft[i].delivery_time) != str and Larper.aircraft[i].delivery_time else Larper.aircraft[i].delivery_time,
                      "Wait Time": Larper.aircraft[i].wait_time,
                      "Cruise Speed":Larper.aircraft[i].cruise_speed,
                      "Fuel Burn":Larper.aircraft[i].fuelPerKM,
                      "Seats":Larper.aircraft[i].seats} 
                      for i in Larper.aircraft]
        
        for route in Larper.routes:
            Larper.routes[route]["Depart"] = Larper.routes[route]["Depart"].isoformat()
            Larper.routes[route]["Arrive"] = Larper.routes[route]["Arrive"].isoformat()
 
        # open gamefile.json in write mode and dump the current game state into it
        gamefile = open("gamefile.json","w") 
        gamefile2 = open('gamefile.txt',"w")
        game_state = {
            "airline_name": Larper.name,
            "money": Larper.money,
            "aircraft": fleet,
            "fuel": Larper.fuel,
            "routes": Larper.routes,
            "country_code": Larper.country_code,
            "base_airport": Larper.base_airport,
            "callsign": Larper.callsign,
            "last on": last_log_on
        }
        # prevent data corruption
        try:
            json.dump(game_state, gamefile)

            print("Game saved. Goodbye!")
            gamefile.close()
            Playing = False
        except:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            print("An error occured while saving", exc_type.__name__)
            traceback.print_exc()
 
        # Actually exit the game loop if there are no errors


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
FUEL_PRICE = round(random.uniform(1.10, 3.30), 2)
print("Working dir:", os.getcwd())
print("Script dir :", Path(__file__).resolve().parent)
print("Looking for:", repr(SAVEFILE))
print("Current fuel price: $", str(FUEL_PRICE), "per kg")
print("Files in folder:", os.listdir(Path(__file__).resolve().parent))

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
                             i["Wear"],
                             i["Destination"],
                             i["Origin"],
                             i["flights"],
                             i["Status"],
                             i["Delivery Time"],
                             i["Wait Time"],
                             i["Cruise Speed"],
                             i["Fuel Burn"],
                             i["Seats"],
                             i["Location"]
                             )
                    for i in game_data["aircraft"]}
        updated_money = game_data["money"]
        updated_fuel = game_data["fuel"]
        #Check every route and check for departures and arrivals
        
        for route in game_data["routes"]:
            # converts the times from the stored ISO format
            game_data["routes"][route]["Depart"] = datetime.fromisoformat(game_data["routes"][route]["Depart"]) if type(
                game_data["routes"][route]["Depart"]) == str else game_data["routes"]["Depart"]
            game_data["routes"][route]["Arrive"] = datetime.fromisoformat(game_data["routes"][route]["Arrive"]) if type(
                game_data["routes"][route]["Arrive"]) == str else game_data["routes"][route]["Arrive"]
            # Replace all the year, date, and day values with the current ones rather than 1/1/1900, which it will default to
            today = date.today()
            game_data["routes"][route]["Depart"] = game_data["routes"][route]["Depart"].replace(
                year=today.year,
                month=today.month,
                day=today.day,)
            game_data["routes"][route]["Arrive"] = game_data["routes"][route]["Arrive"].replace(
                year=today.year,
                month=today.month,
                day=today.day,)
            flight_time = game_data["routes"][route]["Arrive"] - game_data['routes'][route]["Arrive"]
            # Check if any departure time has passed
      
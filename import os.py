
from datetime import datetime, time, date, timedelta,timezone
from AirlineGame import AIRPORTS, Player, Aircraft, AIRCRAFT_MARKET
GAME_START_DATE = datetime.now(timezone.utc).date()
import json
import sys
import traceback
import os
import random

with open("gamefile.json", "r") as gamefile:
        game_data = json.load(gamefile)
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

        # Load aircraft as a dictionary of Aircraft objects
        for route in game_data["routes"]:
            
            game_data["routes"][route]["Depart"] = datetime.fromisoformat(game_data["routes"][route]["Depart"]) if type(game_data["routes"][route]["Depart"]) == str else game_data["routes"]["Depart"]
            game_data["routes"][route]["Arrive"] = datetime.fromisoformat(game_data["routes"][route]["Arrive"]) if type(game_data["routes"][route]["Arrive"]) == str else game_data["routes"][route]["Arrive"]
            today = date.today()
            game_data["routes"][route]["Depart"]= game_data["routes"][route]["Depart"].replace(
            year=today.year,
            month=today.month,
                day=today.day,)
            if datetime.now()>game_data["routes"][route]["Depart"]:
                  if not game_data["routes"][route]["Assignment"] or type(game_data["routes"][route]["Assignment"]) != str:
                    for plane in aircraft:

                        if aircraft[plane].type == game_data["routes"][route]["Aircraft"] and aircraft[plane].status != "flying":
                            aircraft[plane].registration
                            game_data["routes"][route]["Assignment"] = plane
                            aircraft[plane].flights.append(game_data["routes"][route])
                            print(aircraft[plane].registration)
                            if not aircraft[plane].flights:
                                aircraft[plane].flights = []
                            aircraft[plane].flights.append(game_data["routes"][route])
                            game_data["routes"][route]["Assignment"] = aircraft[plane]
                            aircraft[plane].fly(game_data["routes"][route]["Departure airport"],game_data["routes"][route]["Arrival airport"])
                            print( game_data["routes"][route]["revenue"])
                            game_data["money"] += game_data["routes"][route]["revenue"]
                            print(game_data["money"])
                            print()
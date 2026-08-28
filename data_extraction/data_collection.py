import pandas as pd
import requests
import datetime

# three helper functions: fetchBoosterVer, fetchPayload, fetchCoreData, fetchLaunchSite.

def fetch_booster_version(data: pd.DataFrame) -> list:
    """
    takes a pandas dataframe and uses the rocket column to call the spacex
    api and append the data to the lists.
    """
    booster_version = []

    if data.empty:
        raise ValueError("The dataframe is invalid.")

    try:
        for x in data["rocket"]:

            if x:
                response = requests.get("https://api.spacexdata.com/v4/rockets/"+str(x))
                response.raise_for_status()
                r = response.json()
                booster_version.append(r['name'])

        return booster_version

    except Exception as e:
        raise ValueError(f"Error has occured: {e}")        

def fetch_payload(data: pd.DataFrame) -> tuple:
    """
    takes a pandas dataframe and uses the payloads column to call the spacex
    api and append the data to the lists.
    """
    payload_mass = []
    orbit = []
    
    if data.empty:
        raise ValueError("The dataframe is invalid.")

    try:
        for load in data['payloads']:
            if load:
                response = requests.get("https://api.spacexdata.com/v4/payloads/"+load)
                response.raise_for_status()
                r = response.json()
                payload_mass.append(r['mass_kg'])
                orbit.append(r['orbit'])

        return payload_mass, orbit

    except Exception as e:
        raise ValueError(f"Error has occured: {e}")       
    
# helper function to fetch the core data from spacex api
def fetch_core_data(data: pd.DataFrame) -> tuple:
    """
    takes a pandas dataframe and uses the cores column to call the spacex
    api and append the data to the lists.
    """

    block = []
    reused_count = [] 
    serial = []
    outcome = []
    gridfins = []
    flights = []
    reused = []
    legs = []
    landpad = []

    if data.empty:
        raise ValueError("The dataframe is invalid.")

    try:
        for core in data['cores']:

            if core['core'] != None:
                response = requests.get("https://api.spacexdata.com/v4/cores/" + core['core'])
                response.raise_for_status()
                r = response.json()

                # append to the ff. lists
                block.append(r['block'])
                reused_count.append(r['reuse_count'])
                serial.append(r['serial'])
            else:
                block.append(None)
                reused_count.append(None)
                serial.append(None)

            outcome.append(str(core['landing_success']) + ' ' + str(core['landing_type']))
            gridfins.append(core['gridfins'])
            flights.append(core['flight'])
            reused.append(core['reuse'])
            legs.append(core['legs'])
            landpad.append(core['landpad'])

        return block, reused_count, serial, outcome, gridfins, flights, reused, legs, landpad
            
    except Exception as e:
        raise ValueError(f"Error has occured: {e}")   
    

def fetch_launch_site(data: pd.DataFrame) -> tuple:

    """
    takes a pandas dataframe and uses the launchpad column to call the spacex
    api and append the data to the lists.
    """

    latitude = []
    longitude = []
    launch_site = []

    if data.empty:
        raise ValueError("The dataframe is invalid.")
    
    try:
        for x in data['launchpad']:
            if x:
                response = requests.get("https://api.spacexdata.com/v4/launchpads/"+ str(x))
                response.raise_for_status()
                r = response.json()

                latitude.append(r['latitude'])
                longitude.append(r['longitude'])
                launch_site.append(r['name'])           

        return latitude, longitude, launch_site
    
    except Exception as e:
        raise ValueError(f"Error has occured: {e}")

# simple helper function that requests launch data
def request_launch_data(url) -> pd.DataFrame:
    """
    a helper function that fetches the json data from the spacex api and will
    be parsed into a pandas dataframe
    """

    try:
        response = requests.get(url)
        response.raise_for_status()
        r = response.json()

        return pd.json_normalize(r)

    except Exception as e:
        raise ValueError(f"Error has occured: {e}")

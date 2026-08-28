from typing import List, Dict, Optional, Union
from bs4 import BeautifulSoup
import pandas as pd
import requests
import unicodedata

# objs: extract the Falcon 9 data from the wikipedia tables
# create multiple helper functions to help parse the data into a pandas dataframe

def date_time(table_cells) -> List[str]:
    """
    This function returns the data and time from the HTML  table cell
    Input: the  element of a table data cell extracts extra row
    """

    return [data_time.strip() for data_time in list(table_cells.strings)][0:2]

def booster_version(table_cells) -> str:
    """
    This function returns the booster version from the HTML table cell 
    Input: the  element of a table data cell extracts extra row
    """
    out = ''.join([booster_version for i, booster_version in enumerate(table_cells.strings) if i%2==0][0:-1])
    return out

def landing_status(table_cells) -> str:
    """
    This function returns the landing status from the HTML table cell 
    Input: the  element of a table data cell extracts extra row
    """
    out = [i for i in table_cells.strings][0]
    return out

def get_mass(table_cells) -> Union[str, int]:
    mass = unicodedata.normalize("NFKD", table_cells.text).strip()
    if mass and 'kg' in mass:
        new_mass = mass[0:mass.find('kg') + 2]
    else:
        new_mass = 0
    return new_mass

def extract_cols_headers(row) -> Optional[str]:
    """
    This function returns the landing status from the HTML table cell 
    Input: the  element of a table data cell extracts extra row
    """

    if row.br:
        row.br.extract()
    if row.a:
        row.a.extract()
    if row.sup:
        row.sup.extract()

    column = ' '.join(row.stripped_strings)

    if not (column.strip().isdigit()):
        column = column.strip()
        return column

    return None

def fetch_from_wiki(url: str, header: Dict[str, str]) -> List[str]:
    """
    This function requests the falcon9 launch from the wiki url
    and parses all html tables and column names
    Input: url: str, header: dict[str, str]
    """
    try:
        column_names = []
        
        response = requests.get(url, headers=header)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        html_tables = soup.find_all('table')
        first_launch_table = html_tables[2]

        for row in first_launch_table.find_all('th'):

            name = extract_cols_headers(row)
            if name is not None and len(name) > 0:
                column_names.append(name)

        return column_names

    except requests.exceptions.RequestException as e:
        raise ValueError("Error occured: {e}")

    except ExceptionGroup as e:
        raise ValueError("Error occured: {e}")


def data_processing(soup: BeautifulSoup, temp: Dict[str, List]) -> pd.DataFrame:

    try:
        extracted_row = 0

        for tbl_num, table in enumerate(soup.find_all('table', class_='wikitable plainrowheaders collapsible')):

            for rows in table.find_all("tr"):
                if rows.th:
                    if rows.th.string:
                        flight_num = rows.th.string.strip()
                        flag = flight_num.isdigit()
                else:
                    flag = False

                row = rows.find_all('td')

                if flag:
                    extracted_row += 1
                    temp['Flight No.'].append(flight_num) # append to flight num

                    data_timelist = date_time(row[0])
                    date = data_timelist[0].strip(',')
                    temp['Date'].append(date)

                    time = data_timelist[1]
                    temp['Time'].append(time)

                    booster_ver = booster_version(row[1])
                    if not(booster_ver):
                        booster_ver = row[1].a.string
                    temp['Version Booster'].append(booster_ver)

                    
                    launch_site = row[2].a.string if row[2].a else row[2].text.strip()
                    temp['Launch site'].append(launch_site)

                    payload = row[3].a.string if row[3].a else row[3].text.strip()
                    temp['Payload'].append(payload)

                    payload_mass = get_mass(row[4])
                    temp['Payload mass'].append(payload_mass)

                    orbit = row[5].a.string if row[5].a else row[5].text.strip()
                    temp['Orbit'].append(orbit)

                    cust = row[6].a.string if row[6].a else row[6].text.strip()
                    temp['Customer'].append(cust)

                    launch_outcome = list(row[7].strings)[0]
                    temp['Launch outcome'].append(launch_outcome)

                    booster_landing = landing_status(row[8])
                    temp['Booster landing'].append(booster_landing)

        df = pd.DataFrame({key: pd.Series(value) for key, value in temp.items()})

        return df
    
    except Exception as e:
        raise ValueError("Error occured: {e}")

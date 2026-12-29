from datetime import datetime

def get_days_from_today(data_str):
    try:

        data_datetime=datetime.strptime(data_str, "%Y-%m-%d")
        
        pot_data=datetime.now()

        kol_dni=pot_data - data_datetime
    

        return kol_dni.days

    except ValueError:
        return None






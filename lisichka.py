from datetime import datetime
pot_data=datetime.now()


def get_days_from_today(data_str):
    data_datetime=datetime.strptime(data_str, "%Y-%m-%d")
    
    kol_dni=pot_data - data_datetime
    

    return kol_dni.days

n=input ("введите дату в формате год-месяц-число:   ")
try:
    data_datatime=datetime.strptime(n, "%Y-%m-%d")
    print (f"до настоящего времени прошло: {get_days_from_today(n)} дней ")

except ValueError:
    print (f"неправильный формат даты")

































    


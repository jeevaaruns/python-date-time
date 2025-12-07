'''from datetime import date,time,datetime
today=date.today()
now=datetime.now()
print('today date is',today)
print('today time is',now)
print('\n the date components are',today.year,today.month,today.day)'''

import random
import time
def randomdate(start_t,end_t):
    print('random date between ',start_t , end_t)
    randomgenerator=random.random()
    dateFormat='%m/%d/%Y'
    start_time=time.mktime(time.strptime(start_t,dateFormat))
    end_time=time.mktime(time.strptime(end_t,dateFormat))
    random_time=start_time+randomgenerator*(end_time-start_time)
    random_date=time.strftime(dateFormat,time.localtime(random_time))
    return random_date
print('random date = ',randomdate('1/1/2014','7/12/2025'))


def costn(nights):
    hotelc=1000*nights
    return hotelc

def plane_cost(city):
    if 'chennai'==city:
        return 1500
    elif 'dheli'==city:
        return 2000
    elif 'kerala'==city:
        return 2500

def tripc(days,city,spending_money):
    return costn(days)+plane_cost(city)+spending_money
print('total cost of trip ; ',tripc(2,'chennai',2600))





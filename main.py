import time


from sensor import read_temperature, read_pressure, read_rpm
from monitor import check_limits
from logger import log_data



def main():
    print('Industrial Monitoring System Started\n')



    while True:
        temp = read_temperature()
        pressure = read_pressure()
        rpm = read_rpm()


        alerts = check_limits(temp,pressure,rpm)

        log_data (temp,pressure,rpm,alerts)
        print(f'Temp:{temp} | Pressure: {pressure} bar | rpm:{rpm}')


        for alert in alerts:
            print(alert)


        print('-'* 40)
        time.sleep(2)


if __name__ == "__main__":
  main()


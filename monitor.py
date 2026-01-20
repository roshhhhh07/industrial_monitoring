Limits = {
    'temperature':100,
    'pressure' : 10,
    'rpm' : 2500
}



def check_limits(temp,pressure,rpm):
    alerts = []


    if temp > Limits['temperature']:
        alerts.append('temperature exceeds limit')


    if pressure > Limits['pressure']:
        alerts.append('pressure exceeds limit')


    if rpm > Limits['rpm']:
        alerts.append('rpm exceeds limit')


    return alerts

def log_data(temperature,pressure,rpm,alerts):

    with open ('data_log.csv','a') as file:
        file.write(f'{temperature},{pressure},{rpm},{' | '.join(alerts)}\n')

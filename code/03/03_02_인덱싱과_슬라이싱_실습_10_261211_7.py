print("====1번====")
signal = "SIGNAL"
print(signal[0], signal[2], signal[5])  # S, G, L

print("====2번====")
print(signal[-1], signal[-2])  # L A

print("====3번====")
print(signal[:3], signal[2:5])  # SIG GNA

print("====4번====")
text = "temp_sensor"
print(text[:4])  # temp

print("====5번====")
print(text[5:], text[-6:])  # sensor

print("====6번====")
sensor = "sensor_01"
print(sensor[-2:])  # 01

print("====7번====")
signal = "SIGNAL"
print(signal[::2])  # SGA

print("====8번====")
print(signal[::-1])  # LANGIS

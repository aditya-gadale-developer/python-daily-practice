import platform
import psutil

print("processor: ",platform.processor())
print("Architecture: ",platform.machine())
print("Physical Cores:",psutil.cpu_count(logical=False))
print("Logical Cores:",psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()

print("Total Ram: ",RAM.total / (1024 ** 3),"GB")

HDD = psutil.disk_usage("/")

print("Total Disk Size: ",HDD.total / (1024 ** 3),"GB")
print("used Disk Size: ",HDD.used / (1024 ** 3),"GB")
print("free Disk Size: ",HDD.free / (1024 ** 3),"GB")


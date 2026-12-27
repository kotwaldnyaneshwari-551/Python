import platform   #Os info 
import psutil                  

print("processor:",platform.processor)
print("Architecture:",platform.machine)
print("Physical cores",psutil.cpu_count(logical=False))
print("Logical cores",psutil.cpu_count(logical=True))
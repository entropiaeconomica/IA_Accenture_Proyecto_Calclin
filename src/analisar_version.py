import sys
 
print("Python", sys.version.split()[0])
if sys.version_info < (3, 10):
	raise SystemExit("Necesitas Python 3.10 o superior.")
print("Entorno listo")

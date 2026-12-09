import sys

if len(sys.argv) < 2:
    sys.exit("No location specified")
elif len(sys.argv) > 2:
    sys.exit("Too many locations")

print("Camera at", sys.argv[1])
# Network Device and Transmission Media Classification

devices = {
    "Switch": {
        "Layer": "Data Link Layer (Layer 2)",
        "Function": "Connects devices in a LAN and forwards frames using MAC addresses."
    },
    "Router": {
        "Layer": "Network Layer (Layer 3)",
        "Function": "Connects different networks and forwards packets using IP addresses."
    },
    "Bridge": {
        "Layer": "Data Link Layer (Layer 2)",
        "Function": "Connects network segments and filters frames using MAC addresses."
    },
    "Access Point": {
        "Layer": "Data Link Layer (Layer 2)",
        "Function": "Provides wireless connectivity to devices and connects them to a network."
    }
}

media = {
    "Twisted Pair Cable": {
        "Type": "Guided Transmission Medium",
        "Medium": "Copper cable"
    },
    "Coaxial Cable": {
        "Type": "Guided Transmission Medium",
        "Medium": "Copper cable"
    },
    "Optical Fiber": {
        "Type": "Guided Transmission Medium",
        "Medium": "Glass or plastic fiber"
    },
    "Wireless": {
        "Type": "Unguided Transmission Medium",
        "Medium": "Radio waves"
    }
}

print("=" * 60)
print("NETWORK DEVICE CLASSIFICATION REPORT")
print("=" * 60)

for device, information in devices.items():
    print("\nDevice:", device)
    print("Layer:", information["Layer"])
    print("Primary Function:", information["Function"])

print("\n" + "=" * 60)
print("TRANSMISSION MEDIA CLASSIFICATION")
print("=" * 60)

for medium, information in media.items():
    print("\nTransmission Medium:", medium)
    print("Type:", information["Type"])
    print("Medium:", information["Medium"])

print("\n" + "=" * 60)
print("Classification completed successfully.")
print("=" * 60)

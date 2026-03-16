import asyncio
from bleak import BleakScanner

async def test_adapter():
    print("--- Adapter test ---")
    print("Searching for any Bluetooth devices nearby...")

    try:
        devices = await BleakScanner.discover(timeout=5.0)

        if len(devices) == 0:
            print("Error: No devices found.")
            print("Possible causes:")
            print("1. Adapter is damaged or disconnected.")
            print("2. Missing drivers or Bluetooth service is down.")
        else:
            print(f"Success: Found {len(devices)} devices.")
            for d in devices:
                print(f"   - {d.name or 'Unknown'} ({d.address}) RSSI: {d.rssi}")

    except Exception as e:
        print(f"Critical library error: {e}")
        print("Check if Bluetooth is turned on in your system.")

if __name__ == "__main__":
    asyncio.run(test_adapter())

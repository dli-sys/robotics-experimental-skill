# What might be triggered or automated

Starting points for inspiring the user. Versions, options and licenses differ, so confirm in the manual of the exact model before promising.

## How to look

1. Ask for the model number or a photo of the back panel. Connectors tell a lot: USB, Ethernet, RS-232, BNC, terminal blocks, a 3.5 mm jack.
2. Search the manual for: API, SDK, remote, SCPI, serial, Modbus, trigger, TTL, GPIO, sync, external, command line, scripting, batch, export.
3. Prefer, in this order: official API, documented network or serial commands, hardware trigger line, command line or batch export, a relay or MOSFET on the power, and only then a program that clicks the screen.

Check voltage and current before wiring anything to a trigger, and let the user make the connection. A wrong level can destroy a device.

## Common cases

| They have | They may not know |
|---|---|
| Motion capture (OptiTrack, Vicon, Qualisys and others) | Often a live stream, remote start and stop with a take name, a sync output, and batch export without clicking each take |
| Robot arm (Universal Robots, Franka, KUKA, ABB, xArm and others) | Network interfaces for motion and live state; digital outputs can switch a pump or motor |
| Force and torque sensor (ATI, Bota, OnRobot, Robotiq and others) | May stream over Ethernet, EtherCAT, USB or serial; others read through a DAQ card |
| NI DAQ | Python can read it, and it can also send the trigger to other devices |
| Arduino or ESP32 | Serial, Bluetooth or WiFi; can be the trigger source and the clap LED |
| Webcam, industrial camera, high-speed camera | Webcams record from Python; industrial and high-speed cameras often have a trigger input and an SDK |
| Action camera, phone, DSLR, mirrorless | HDMI into a capture card makes nearly any of them a webcam; some have network or USB control; OBS Studio can be started, paused and stopped from Python; otherwise let it run and clap ([camera-only.md](camera-only.md)) |
| Force gauge, scale, caliper | Many have a USB or serial output that prints the reading |
| Power supply, function generator, oscilloscope | Many accept SCPI text commands over USB or Ethernet |
| Syringe pump, linear stage | Many accept serial commands; some have trigger terminals |
| Pump, valve, heater, fan, vibration motor | A suitable relay or MOSFET makes them switchable |
| Tensile tester, fatigue tester | May have an API or serial commands; often a method file, data export, analog output or external trigger. Four levels of connection, down to a script that only leads the person: [characterization.md](characterization.md) |
| A device that cannot be connected | A clap, tap, wire or two LEDs make it alignable ([unsynced-camera.md](unsynced-camera.md)) |
| LabVIEW, MATLAB, vendor software | May be called from a script, or may watch a folder or network command |
| Software with no API at all | Auto-export to a folder, hot keys, and screen automation as a last resort |

## How to say it

One idea, what it saves, how hard it is, and that it is optional:

> "Your power supply's manual lists remote commands over USB. If so, the program could step the voltage itself, about an hour to set up, and you would not have to stand there for 40 trials. Want me to check, or shall we turn the knob by hand for the first one?"

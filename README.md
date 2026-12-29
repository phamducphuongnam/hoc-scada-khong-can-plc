# Learn SCADA without a PLC

Hands-on SCADA lessons you can run on one computer. A Python script plays the equipment and the PLC, and [FUXA](https://github.com/frangoteam/FUXA) (open source, MIT license) shows the screen.

| Lesson | What you build | Video |
|---|---|---|
| [1. Water tank](lesson_01_en/) | Tank screen over Modbus TCP, auto and manual mode, high alarm, a first interlock | [Watch (1:59)](https://youtu.be/JXEDro5HzjA) |
| [2. PLC interlock](lesson_02_en/) | Find out why a correct overflow interlock still lets the tank overflow, prove it with tests, then fix it in Structured Text | [Watch (1:43)](https://youtu.be/gwMf8gYaU3Y) |
| [3. ISA-95 levels](lesson_03_en/) | See why the ERP reports 870 bottles when 509 were good, then fix a report that breaks after a power loss | Coming 2 Jan 2027 |

Start with [lesson_01_en/README.md](lesson_01_en/README.md). Lesson 1 needs Python 3.8 or newer and Node.js; lesson 2 needs STruC++ and a C++ compiler; lesson 3 needs only Python 3. Tested on macOS, not on Windows yet.

Stuck, or found a mistake? Open an issue and include your operating system and the FUXA log.

These are training models with simulated data. Do not use them to control real equipment.

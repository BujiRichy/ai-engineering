Storage from bitrate:

Bitrate in Mbps ÷ 8 = MB per second, per camera.
× 86,400 (seconds in a day) = MB per day, per camera.
× number of cameras.
× number of days.
÷ 1,000,000 = TB.

PoE budget check:

Power per camera × number of cameras = total power.
Compare the total with the switch's total PoE budget.
Spare = budget − total. A negative result means it doesn't fit.
Also check that each camera is within its own port's power.

What the 8 is

There are 8 bits in 1 byte.

Camera bitrates are measured in megabits per second (Mbps). A bit is the smallest piece of digital data.
Storage is measured in bytes (MB, GB, TB). A byte is a group of 8 bits.

So to turn a bitrate into storage, you divide by 8 to convert bits into bytes. For example, a camera at 4 Mbps records 4 ÷ 8 = 0.5 MB of data every second. Then the rest of the steps scale that up: by 86,400 seconds in a day, by the number of cameras, and by the number of days.

A small way to remember it: lowercase b means bits, capital B means bytes. So Mbps is megabits per second, and MB is megabytes. That's the only trap here, and it's the reason the step is there.
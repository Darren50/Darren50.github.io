---
layout: page
title: Homemade 360° Lidar
heading: Homemade 360° lidar (in progress)
subtitle: Personal project, 2026. Building my own spinning lidar and testing it against a real one.
permalink: /work/homemade-lidar/
back:
  title: All work
  url: /work/
---

I used an RPLIDAR in a robotics module, but it was a black box to me. I could use the data it gave me without really
knowing how it worked inside. So I'm building my own.

It uses a TF-Luna, which is a time-of-flight sensor that only measures distance to a single point. I spin it with a
28BYJ-48 stepper motor and read everything on a Raspberry Pi 5. To find out if it's any good, I compare it against a
real RPLIDAR A1.

![RPLIDAR A1, stepper motor, driver board and Raspberry Pi on my desk](/images/homemade-lidar/parts.jpg){: .portrait}

The parts. The big black disc is the RPLIDAR A1. The stepper motor is on the left, its ULN2003 driver board is on the
right, and the Pi 5 is at the bottom.
{: .caption}

## Soldering the sensor wires

The TF-Luna talks to the Pi over UART, so the first job was joining its thin wires to ones that fit the Pi's pins.

![Two wires held in a helping hand, ready to be soldered together](/images/homemade-lidar/soldering.jpg){: .portrait}

Joining two wires. The helping hand did a lot of the work here.
{: .caption}

## Getting a distance out of it

Before adding a motor, I wanted to see one correct number. The TF-Luna sends 9-byte frames that always start with two
`Y` characters (0x59), and the next two bytes are the distance. A few lines of Python were enough to check it:

![Terminal printing distance readings of 60 to 61 cm](/images/homemade-lidar/tf-luna-test.jpg)

First readings. It stayed at 61 cm, with a single 60.
{: .caption}

That quick test trusts whatever arrives. The version I use now also checks the checksum in the last byte, and throws
away readings where the signal is too weak:

```python
d = ser.read(7)
if len(d) == 7 and (0x59 + 0x59 + sum(d[:6])) & 0xFF == d[6]:
    dist = d[0] + d[1] * 256
    strength = d[2] + d[3] * 256
    if strength >= 100 and strength != 65535:
        return dist
```

## Making it spin

Next I mounted the sensor on the stepper motor. The motor runs in half-step mode through the ULN2003 driver, where 4,096
steps make one full turn. There's no encoder, so I get the angle by counting steps.

<video class="clip" controls muted playsinline preload="metadata" width="352" height="624" poster="/images/homemade-lidar/scanning-poster.jpg">
  <source src="/images/homemade-lidar/scanning.mp4" type="video/mp4">
</video>

The TF-Luna turning during a scan.
{: .caption}

I take a reading every 16 steps, which is 256 tries per turn, and around 230 of them come back usable. The steps alone
take about 6 seconds per turn. The wires twist as it spins, so after each scan the motor turns all the way back to
unwind them.

## Comparing it with the RPLIDAR

I put both sensors in the same spot and plotted them on the same scale. One small thing I had to fix was that the
RPLIDAR counts angles clockwise and mine counts anticlockwise, so I flip one of them before plotting.

My first scan looked neat until I compared the two. Mine was a smooth ring, about 48 cm away in every direction. The
RPLIDAR saw separate surfaces between 15 and 50 cm, with open gaps between them.

This couldn't just be a mistake in my angles. Mirroring or rotating a scan can't close its gaps, so my beam had to be hitting something in every direction. The only thing all around the sensor was the desk.

The most likely cause is that the sensor was tilted slightly downwards. The beam sits about 3 cm above the desk, so a
tilt of only about 4° is enough for it to hit the desk around 45 cm away. I'll know for sure once I scan again with it
level.

## What I learnt so far

- **A clean-looking result can still be wrong.** The ring looked neat, and without the RPLIDAR next to it I might have
  believed it.
- **Small angles matter.** With the sensor this close to the desk, a few degrees of tilt can ruin the whole scan.
- **Test one part at a time.** I knew the sensor and the serial code worked before I added the motor, so when the scan
  looked odd I could go straight to checking how it was mounted.

## What's next

1. Level the sensor, raise it higher off the desk, and run the comparison again.
2. Add a slip ring so it can spin continuously without twisting the wires.
3. Mount it on a 4WD robot and use it for mapping.

## Code

- [scan.py](https://github.com/Darren50/Darren50.github.io/blob/main/code/homemade-lidar/scan.py) runs one sweep with
  my lidar and saves the points.
- [rp_scan.py](https://github.com/Darren50/Darren50.github.io/blob/main/code/homemade-lidar/rp_scan.py) does the same
  with the RPLIDAR A1.

**Parts and tools:** Raspberry Pi 5, TF-Luna, 28BYJ-48 stepper motor, ULN2003 driver, RPLIDAR A1, Python, pyserial,
gpiozero, Matplotlib

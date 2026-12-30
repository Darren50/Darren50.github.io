---
layout: page
title: Homemade 360° Lidar
heading: Homemade 360° lidar (in progress)
permalink: /work/homemade-lidar/
back:
  title: All work
  url: /work/
---

{% include wip.html id="top" %}

I used an RPLIDAR in a robotics module (CG2111A), but back then it was a black box to me and we didn't really get to explore as much with it. I could use the data it gave me without really
knowing how it worked inside. In addition, the lidar is one of the more expensive components, roughly > SGD 100, hence I'm attempting to build a cheaper version of my own.

![Online listings for RPLIDAR sensors, from S$138.68 to S$826.60](/images/homemade-lidar/rplidar-prices.jpg)

RPLIDAR prices I found online. The A1 is the cheapest here at S$138.68.
{: .caption}

Mine uses a TF-Luna, which is a time-of-flight sensor that only measures distance to a single point. I spin it with a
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

I put both sensors in the same spot and scanned with each one. The red dot is the sensor and the axes are in cm.

<div class="pair">
  <figure>
    <img src="/images/homemade-lidar/scan-homemade.png" alt="Scan from my lidar: 238 points in a rough ring around the sensor">
    <figcaption>Mine, 238 points</figcaption>
  </figure>
  <figure>
    <img src="/images/homemade-lidar/scan-rplidar.png" alt="Scan from the RPLIDAR A1: 193 points in short separate lines with gaps between them">
    <figcaption>RPLIDAR A1, 193 points</figcaption>
  </figure>
</div>

They should look alike, and they really don't. The RPLIDAR drew short, separate surfaces anywhere from about 15 to 68 cm
away, with big gaps between them. Mine drew one big ring, with almost every point between 40 and 55 cm.

This couldn't just be a mistake in my angles. Mirroring or rotating a scan can't turn separate surfaces into a ring, so
my beam was hitting something almost all the way round. The only thing all around the sensor was the desk.

## What I think went wrong

**The sensor was probably pointing slightly down.** The beam sits about 3 cm above the desk, so a tilt of only 4° makes
it hit the desk around 43 cm away. That is right in the range of my ring.

**The tilt probably wasn't even.** The ring is about 40 cm away on the right but closer to 50 cm on the left and at the
bottom. If the sensor were tilted by the same amount the whole way round, I'd expect a proper circle. So I think the
mount leans or wobbles as it turns.

**Something changed during the sweep.** The scan starts at 0° (the right side) and goes anticlockwise. The first quarter
is a clean line, but after that the points spread out by a few cm. When it gets back to the start it reads about 45 cm
instead of 40, so the two ends don't meet. My guess is that the wires tug on the sensor as they twist.

**I'm not sure about the gap at the bottom right.** The RPLIDAR saw something about 21 cm away on that side. The TF-Luna
can't measure anything closer than 20 cm, so it might have been too close for mine to read. I'd need to mark which way
both sensors are facing to be sure.

So this scan is mostly a map of my desk. The distance readings themselves seem fine, since the sensor gave steady numbers
when it wasn't moving. The part I need to fix is how it's mounted.

## What I learnt so far

- **More points doesn't mean a better scan.** Mine had 238 points and the RPLIDAR had 193, but the RPLIDAR's were the
  ones that showed real objects.
- **A neat result can still be wrong.** A ring looks like a sensible room scan if you have nothing to compare it with.
- **Small angles matter.** With the sensor this close to the desk, a few degrees of tilt can ruin the whole scan.
- **Test one part at a time.** I had already checked the sensor without the motor, so I knew to look at the mounting
  first.

## What's next

1. Make a stiffer mount, level the sensor and raise it higher off the desk.
2. Mark the 0° direction on both sensors, then run the comparison again with both plots on the same scale.
3. Add a slip ring so it can spin continuously without twisting the wires.
4. Mount it on a 4WD robot and use it for mapping.

## Code

- [scan.py](https://github.com/Darren50/Darren50.github.io/blob/main/code/homemade-lidar/scan.py) runs one sweep with
  my lidar and saves the points.
- [rp_scan.py](https://github.com/Darren50/Darren50.github.io/blob/main/code/homemade-lidar/rp_scan.py) does the same
  with the RPLIDAR A1.

**Parts and tools:** Raspberry Pi 5, TF-Luna, 28BYJ-48 stepper motor, ULN2003 driver, RPLIDAR A1, Python, pyserial,
gpiozero, Matplotlib

{% include wip.html %}

---
layout: page
title: Work
heading: Selected work
permalink: /work/
---

<ul class="list">
  <li id="homemade-lidar">
    <span class="when">2026</span>
    <a class="title" href="{{ '/work/homemade-lidar/' | relative_url }}">Homemade 360° Lidar (in progress)</a>
    <p>My own spinning lidar, made from a single-point distance sensor, a stepper motor and a Raspberry Pi 5. I'm testing
      it against a real RPLIDAR A1 to see how close I can get.</p>
    <div class="tags">
      <span class="tag">Raspberry Pi 5</span><span class="tag">Python</span><span class="tag">TF-Luna</span>
      <span class="tag">Stepper Motor</span><span class="tag">UART</span><span class="tag">RPLIDAR A1</span>
      <span class="tag">Soldering</span><span class="tag">Matplotlib</span>
    </div>
  </li>
  <li id="fpga-poker">
    <span class="when">2026</span>
    <a class="title" href="{{ '/work/fpga-poker/' | relative_url }}">FPGA Texas Hold'em</a>
    <p>An EE2026 project: no-limit Texas Hold'em built entirely in Verilog on a Basys 3. I built the AI opponents, which estimate their
      odds by playing out 256 random futures in hardware, plus a UART link that lets two boards play the same game.</p>
    <div class="tags">
      <span class="tag">Verilog</span><span class="tag">Vivado</span><span class="tag">Basys 3</span>
      <span class="tag">FPGA</span><span class="tag">Monte Carlo</span><span class="tag">UART</span>
      <span class="tag">Pmod OLED</span><span class="tag">C</span>
    </div>
  </li>
  <li id="locked-in">
    <span class="when">2026</span>
    <a class="title" href="{{ '/work/locked-in/' | relative_url }}">Locked-In</a>
    <p>An AI-assisted physical study companion for NUS Orbital (Apollo 11, the second-highest tier). A Raspberry Pi 5 bot with camera-based focus
      detection pauses your Pomodoro timer when you drift off, and a React web app syncs tasks and study sessions in
      real time.</p>
    <div class="tags">
      <span class="tag">Raspberry Pi 5</span><span class="tag">Python</span><span class="tag">MediaPipe</span>
      <span class="tag">Pillow</span><span class="tag">Groq API</span><span class="tag">React</span>
      <span class="tag">Firebase</span><span class="tag">Firestore</span><span class="tag">pytest</span>
      <span class="tag">Vitest</span><span class="tag">GitHub Actions</span><span class="tag">Fusion 360</span>
      <span class="tag">3D Printing</span>
    </div>
  </li>
  <li id="alex-to-the-rescue">
    <span class="when">2026</span>
    <span class="title">Alex to the Rescue</span>
    <p>A search-and-rescue robot built as a team for CG2111A. The Arduino Mega is programmed in bare-metal C and streams
      its sensor data to a Raspberry Pi over TCP in real time, with LIDAR mapping using SLAM.</p>
    <div class="tags">
      <span class="tag">Arduino Mega</span><span class="tag">Bare-metal C</span><span class="tag">Raspberry Pi</span>
      <span class="tag">TCP</span><span class="tag">LIDAR</span><span class="tag">SLAM</span>
    </div>
  </li>
  <li>
    <span class="when">2022</span>
    <a class="title" href="{{ '/work/xr-model-portal/' | relative_url }}">XR Model Portal</a>
    <p>An organisation-wide 3D model sharing platform, built end to end during my DSTA internship and deployed across the
      whole organisation.</p>
    <div class="tags">
      <span class="tag">Laravel</span><span class="tag">PHP</span><span class="tag">JavaScript</span>
      <span class="tag">jQuery</span><span class="tag">Bootstrap</span><span class="tag">SQL Server</span>
      <span class="tag">MySQL</span><span class="tag">Python</span><span class="tag">Blender API</span>
      <span class="tag">model-viewer</span><span class="tag">UML</span><span class="tag">Adobe XD</span>
    </div>
  </li>
  <li>
    <span class="when">2022</span>
    <a class="title" href="{{ '/work/saveurfood/' | relative_url }}">SaveUrFood</a>
    <p>An Android food-tracking app that fights food waste with barcode scanning, AI image-to-text and expiry-date
      reminders.</p>
    <div class="tags">
      <span class="tag">Android Studio</span><span class="tag">Java</span><span class="tag">Firebase Auth</span>
      <span class="tag">SQLite</span><span class="tag">Google Lens OCR</span><span class="tag">Barcode Scanning</span>
    </div>
  </li>
</ul>

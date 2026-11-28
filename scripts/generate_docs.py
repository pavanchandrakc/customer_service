"""
Script to generate the PavanTech knowledge base documents as .txt files.
Creates realistic text files with metadata headers for:
- 4 models: Pavan Lite, Pavan X1, Pavan X2, Pavan X2 Pro
- Company-wide policies: Warranty, Repair Pricing, Service Centers, FAQ
"""

import os

DOCUMENTS = {
    # ------------------ PAVAN LITE ------------------
    "data/devices/pavan_lite_manual.txt": """---
brand: PavanTech
model: Pavan Lite
doc_type: specs_manual
title: Pavan Lite Specifications and User Manual
---

# Pavan Lite - Specifications & Hardware Overview

The Pavan Lite is PavanTech's entry-tier smartphone designed for high endurance and essential everyday performance.

## Key Hardware Specifications
- Display: 6.5-inch IPS LCD, 1600 x 720 HD+ resolution, 60Hz refresh rate.
- Processor: Octa-core PavanCore T600 (12nm).
- RAM & Storage: 4GB LPDDR4X RAM with 64GB or 128GB eMMC 5.1 internal storage. Expandable up to 512GB via dedicated MicroSD card slot.
- Battery: 5,000 mAh high-capacity Lithium-Polymer battery.
- Charging: 18W Wired Fast Charging via standard USB Type-C 2.0 port. Note: Pavan Lite does NOT support wireless charging.
- Water & Dust Ingress Rating: No official IP rating. The device features water-repellent P2i nano-coating for accidental light splashes only. It is NOT waterproof and cannot be submerged.
- Biometrics: Side-mounted capacitive fingerprint sensor integrated with the power button.
- Audio: 3.5mm headphone jack, single downward-firing mono speaker.
- Operating System: PavanOS 1.0 (Lite Edition) built on Android.

## Standard Hardware Reset Instructions
If the device becomes frozen or unresponsive:
1. Press and hold the Power Button and Volume Down Button simultaneously for 7 seconds.
2. Release both buttons immediately when the PavanTech boot logo appears on the LCD screen.
3. Allow the device 30-45 seconds to perform a clean system restart.
""",

    "data/devices/pavan_lite_troubleshooting.txt": """---
brand: PavanTech
model: Pavan Lite
doc_type: troubleshooting
title: Pavan Lite Troubleshooting Guide
---

# Pavan Lite - Comprehensive Troubleshooting Guide

## 1. Battery & Power Issues

### Issue: Rapid Battery Drain
- Root Cause: Background applications syncing continuously or screen brightness set to maximum.
- Resolution Steps:
  1. Navigate to Settings > Battery > Battery Saver and enable Adaptive Battery.
  2. Check Battery Usage for misbehaving third-party apps consuming above 15% power in the background. Tap the offending application and select Restrict Background Activity.
  3. Reduce screen timeout to 30 seconds under Settings > Display > Screen Timeout.
  4. Note that normal standby battery drain for the 5,000 mAh battery is 3% to 5% overnight (8 hours). If drain exceeds 20% in standby without active apps, run a battery diagnostic via Settings > Support > Diagnostics.

### Issue: Device Not Charging or Charging Slowly
- Specifications: The Pavan Lite charges at a maximum of 18W (9V/2A). A full 0-100% charge takes approximately 1 hour and 50 minutes.
- Resolution Steps:
  1. Ensure you are using the official 18W PavanTech charger or an authorized Quick Charge 3.0 / USB-PD compliant adapter.
  2. If the battery percentage does not increment or shows "Slow Charging":
     - Inspect the USB Type-C port on the bottom for lint or debris using a wooden or plastic toothpick. Never use metal pins.
     - Test with an alternative USB-C cable.
  3. If charging stops at 80%, check whether Smart Charging Protection is enabled in Settings > Battery, which pauses charging to preserve battery longevity.

## 2. Screen & Touch Responsiveness

### Issue: Touch Screen Latency or Ghost Touches
- Resolution Steps:
  1. Remove any thick third-party tempered glass screen protectors that lack high-sensitivity touch ratings.
  2. Clean the LCD panel with a dry microfiber cloth; moisture, grease, or static buildup on the 60Hz capacitive glass can cause ghost touch registrations.
  3. Perform a soft reboot: Hold Power + Volume Down for 7 seconds.
  4. If ghost touch persists in Safe Mode, it indicates physical digitizer damage requiring screen replacement.

## 3. Thermal & Overheating Management
- Thresholds: Normal operating temperature is between 25°C and 38°C. If internal battery temperature reaches 43°C, the device enters thermal throttling mode.
- Protection Mechanism: When the device exceeds 45°C, Pavan Lite displays a "Device Temperature Warning" and automatically disables the camera flash, dims the LCD brightness by 40%, and reduces CPU clock speed.
- Recovery: Move the phone away from direct sunlight, remove protective phone cases, cease intensive gaming or video recording, and allow 10 minutes of idle cooling.

## 4. Water or Liquid Exposure Protocol
- Warning: Pavan Lite does NOT have an IP67 or IP68 water resistance rating. Liquid damage is not covered under the standard warranty.
- Immediate Emergency Steps:
  1. Immediately power down the phone if it is on. Do NOT attempt to turn it on or plug it into a charger.
  2. Wipe the exterior thoroughly with an absorbent lint-free towel.
  3. Gently tap the phone against your palm with the USB-C port facing downward to shake out trapped moisture.
  4. Leave the phone in an upright position in a well-ventilated dry room for at least 24 hours. Do NOT use heat guns, hair dryers, or place the phone in rice (rice dust damages the charging port and speaker grill).
  5. Bring the phone to an authorized PavanTech Service Center for chemical drying and corrosion inspection.

## 5. Software Freezes & Safe Mode
### Booting into Safe Mode:
1. With the device powered on, press and hold the Power Button until the Power Off menu appears.
2. Touch and hold the Power Off icon on the screen until the "Reboot to Safe Mode" prompt appears.
3. Tap OK. The device will restart, and "Safe Mode" will be displayed in the lower-left corner.
4. If freezes cease while in Safe Mode, uninstall recently downloaded third-party apps.
""",

    # ------------------ PAVAN X1 ------------------
    "data/devices/pavan_x1_manual.txt": """---
brand: PavanTech
model: Pavan X1
doc_type: specs_manual
title: Pavan X1 Specifications and User Manual
---

# Pavan X1 - Specifications & Hardware Overview

The Pavan X1 is PavanTech's balanced mid-range device offering vibrant visuals and rapid day-to-day charging.

## Key Hardware Specifications
- Display: 6.67-inch FHD+ AMOLED display, 2400 x 1080 resolution, 90Hz adaptive refresh rate, 1000 nits peak brightness.
- Processor: Octa-core PavanSilicon 720 (6nm).
- RAM & Storage: 6GB / 8GB LPDDR4X RAM with 128GB UFS 2.2 internal storage.
- Battery: 4,500 mAh single-cell Lithium-Ion battery.
- Charging: 33W PavanTech FastCharge (11V/3A). Reaches 0-50% in 28 minutes, 0-100% in 62 minutes. Wireless charging is NOT supported on the Pavan X1.
- Water & Dust Ingress Rating: IP54 certified. Protected against dust ingress and splashing water from any direction. Not designed for water immersion or heavy swimming.
- Biometrics: In-display optical fingerprint scanner and 2D AI Face Unlock.
- Audio: Dual stereo speakers with Dolby Atmos tuning. No 3.5mm headphone jack.
- Operating System: PavanOS 2.0 with 2 years of guaranteed major OS upgrades.

## Standard Hardware Reset Instructions
If the Pavan X1 is unresponsive:
1. Press and hold the Power Button and Volume Up Button simultaneously for 10 seconds.
2. Continue holding until the phone vibrates and the PavanTech animated boot logo appears.
3. Release both buttons and allow normal boot sequence to complete.
""",

    "data/devices/pavan_x1_troubleshooting.txt": """---
brand: PavanTech
model: Pavan X1
doc_type: troubleshooting
title: Pavan X1 Troubleshooting Guide
---

# Pavan X1 - Comprehensive Troubleshooting Guide

## 1. Battery & Charging Troubleshooting

### Issue: 33W Fast Charging Not Activating
- Symptom: Phone charges at standard 5W/10W speed and displays "Charging" instead of "33W FastCharge" on the lockscreen.
- Resolution Steps:
  1. The 33W FastCharge protocol requires the proprietary PavanTech 33W adapter and the heavy-gauge orange-accented USB-C cable included in the box. Third-party standard chargers will default to 10W-15W USB-PD.
  2. Inspect the lock screen: If the charging animation shows a single lightning bolt instead of double bolts, re-seat both ends of the cable.
  3. Ensure the room temperature is below 35°C. The Pavan X1 battery controller throttles charging speed if the phone's internal sensor reads above 40°C.
  4. Clean the USB-C port using compressed air or an antistatic brush.

### Issue: Overnight Battery Drainage
- Resolution Steps:
  1. Disable Always-On Display (AOD) scheduled mode or set it to "Tap to show for 10 seconds" under Settings > Display > Always-On Display. Full-time AOD consumes 8-10% battery overnight.
  2. Check Settings > Location > Wi-Fi and Bluetooth Scanning and turn both toggles OFF to prevent background beacon scanning.
  3. If battery health is degraded below 80% (visible in Settings > Battery Health), schedule a genuine battery replacement at a PavanTech center.

## 2. AMOLED Display & Touch Issues

### Issue: Screen Flickering or Green Tint at Low Brightness
- Resolution Steps:
  1. The Pavan X1 features a 90Hz AMOLED panel. At low brightness, PWM (Pulse Width Modulation) flicker may be perceptible to sensitive eyes.
  2. Enable DC Dimming / Anti-Flicker Mode by going to Settings > Display > Advanced > Anti-Flicker.
  3. Set Refresh Rate to Standard (60Hz) temporarily in Settings > Display > Refresh Rate to test if the flicker is refresh-rate dependent.
  4. If a permanent green or purple line appears vertically across the panel, this is a hardware gate failure covered under warranty (provided there is no drop damage).

## 3. Thermal Throttling & Temperature Warnings
- Operating Parameters: Normal load operating temperature is 30°C to 41°C.
- Throttling Triggers: At 44°C, PavanOS reduces refresh rate from 90Hz to 60Hz automatically. At 47°C, intensive apps and games are suspended, and a high-temperature warning modal is displayed.
- Mitigation: Avoid charging while playing graphics-intensive games. Remove heavy silicone or leather protective cases while fast charging.

## 4. Water Ingress & IP54 Guidelines
- IP54 Limitations: IP54 resists rain and water splashes. It will NOT survive submersion in sinks, pools, or ocean water.
- Moisture Detected Warning:
  - If the warning "Moisture detected in charging port. Unplug charger" appears, charging is electronically disabled to prevent electrolytic pin erosion.
  - Do NOT insert cotton buds or paper towels into the port.
  - Leave the phone horizontal with the port facing an airflow source (fan) for 2 to 3 hours until the sensor alert disappears.

## 5. System Crashes & Recovery Mode
If the device fails to boot into PavanOS:
1. Power off the device completely.
2. Hold Power Button + Volume Up until the Recovery Mode screen appears.
3. Use volume buttons to highlight Wipe Cache Partition and tap Power to confirm. This clears corrupted system cache without erasing personal photos or contacts.
4. Select Reboot System Now.
""",

    # ------------------ PAVAN X2 ------------------
    "data/devices/pavan_x2_manual.txt": """---
brand: PavanTech
model: Pavan X2
doc_type: specs_manual
title: Pavan X2 Specifications and User Manual
---

# Pavan X2 - Specifications & Hardware Overview

The Pavan X2 is PavanTech's premium flagship smartphone engineered with flagship performance, advanced cooling, and IP68 certification.

## Key Hardware Specifications
- Display: 6.74-inch 1.5K AMOLED (2772 x 1240), 120Hz dynamic refresh rate, HDR10+, 1600 nits peak brightness.
- Processor: Octa-core PavanSilicon 880 (4nm) with LiquidVapor Chamber cooling.
- RAM & Storage: 8GB / 12GB LPDDR5X RAM with 256GB / 512GB UFS 3.1 storage.
- Battery: 4,800 mAh high-density battery.
- Charging: 67W PavanTech TurboCharge wired charging (0-100% in 38 minutes). Compatible with standard 45W USB-PD PPS chargers. Does NOT support wireless charging (reserved for X2 Pro).
- Water & Dust Ingress Rating: IP68 certified under IEC standard 60529 (submersion up to 1.5 meters in fresh water for up to 30 minutes).
- Biometrics: Ultra-fast in-display optical fingerprint scanner and 2D Face Unlock.
- Connectivity: 5G Dual SIM, Wi-Fi 6E, Bluetooth 5.3, NFC with PavanPay.
- Operating System: PavanOS 2.5 with 3 years of major OS upgrades and 4 years of security patches.

## Standard Hardware Reset Instructions
If the Pavan X2 freezes:
1. Press and hold the Power Button and Volume Down Button simultaneously for 12 seconds.
2. Hold through the initial screen vibration until the secondary haptic pulse triggers and the PavanTech logo appears.
3. Release both buttons.
""",

    "data/devices/pavan_x2_troubleshooting.txt": """---
brand: PavanTech
model: Pavan X2
doc_type: troubleshooting
title: Pavan X2 Troubleshooting Guide
---

# Pavan X2 - Comprehensive Troubleshooting Guide

## 1. Battery & 67W TurboCharge Issues

### Issue: 67W TurboCharge Handshake Failure
- Description: The phone only charges at standard 15W speed despite being plugged into the official 67W power adapter.
- Resolution Steps:
  1. Inspect the cable for the proprietary 6A E-marker identification chip. Third-party 3A cables will restrict the charger to 27W or 18W.
  2. Verify that Settings > Battery > TurboCharge Acceleration is toggled ON. When disabled, the phone uses gentle 30W charging to minimize long-term battery wear.
  3. Thermal Throttle: If battery temperature is above 37°C when plugged in, TurboCharge will limit power to 33W until the battery cools down. Place the phone on a cool, hard surface rather than on a bed or sofa.

### Issue: Battery Drain on 120Hz Display
- Resolution Steps:
  1. Go to Settings > Display > Refresh Rate and switch from "Forced 120Hz" to "Dynamic Adaptive (1-120Hz)". Dynamic mode automatically lowers refresh rate to 30Hz or 10Hz when viewing static images or reading text, saving up to 18% battery.
  2. Turn on Dark Mode under Settings > Display. Because the AMOLED display turns off black pixels completely, Dark Mode saves significant energy on 1.5K panels.

## 2. IP68 Submersion & Moisture Management

### Guidelines for Water Exposure:
- The Pavan X2 is IP68 rated for fresh water up to 1.5 meters for 30 minutes.
- Important Exclusions: Salt water (ocean), chlorinated swimming pool water, soapy water, hot tubs/saunas are NOT covered. Salt and chlorine corrode the rubber seals and charging pins.
- Post-Submersion Water Clearing:
  1. If submerged in chlorinated or dirty water, rinse gently with clean tap water for 5 seconds.
  2. Wipe dry with a microfiber cloth.
  3. Open the phone dialer and enter *#*#5478#*#* to trigger the Pavan Speaker Water Ejection Tone, which vibrates the dual speaker membranes at 165Hz to expel trapped water droplets.
  4. Wait a minimum of 4 hours before connecting any wired charger. Wireless charging is not supported on this model.

## 3. Screen Tint & Touch Responsiveness

### Issue: Color Calibration Discrepancy or Jitter
- Resolution Steps:
  1. Go to Settings > Display > Color Scheme. Change from "Vivid" to "Standard / Natural" for sRGB color accuracy.
  2. Adjust the color temperature slider to Warm if whites appear overly blue or cool.
  3. If touch jitter occurs during fast gaming: Go to Settings > System > Game Space and calibrate Touch Sampling Rate to 360Hz.

## 4. Software Crashes & Bootloop Resolution
- If the device reboots randomly after a firmware update:
  1. Connect the phone to a PC or charger.
  2. Hold Power + Volume Down for 12 seconds to perform a hard reboot.
  3. If bootloop persists, boot into Recovery: Turn off device, hold Power + Volume Up until the Pavan Recovery menu displays.
  4. Select Safe Boot to disable newly installed system modules.
""",

    # ------------------ PAVAN X2 PRO ------------------
    "data/devices/pavan_x2_pro_manual.txt": """---
brand: PavanTech
model: Pavan X2 Pro
doc_type: specs_manual
title: Pavan X2 Pro Specifications and User Manual
---

# Pavan X2 Pro - Specifications & Hardware Overview

The Pavan X2 Pro is PavanTech's ultimate luxury flagship device featuring dual-cell 120W HyperCharge, wireless charging, and an LTPO 144Hz curved display.

## Key Hardware Specifications
- Display: 6.82-inch 2K QHD+ (3168 x 1440) LTPO 4.0 AMOLED, 1-144Hz variable refresh rate, 2600 nits peak outdoor brightness, Gorilla Glass Armor.
- Processor: Octa-core PavanSilicon 900 Ultra (3nm) with Dual-Vapor Cooling and Graphene Heat Spreaders.
- RAM & Storage: 12GB / 16GB LPDDR5X RAM with 512GB / 1TB UFS 4.0 high-speed storage.
- Battery: 5,000 mAh Dual-Cell battery (2 x 2,500 mAh cells wired in series).
- Wired Charging: 120W PavanTech HyperCharge. Delivers 0-100% full charge in just 19 minutes using the 120W GaN charger.
- Wireless Charging: 50W PavanTech AirCharge wireless charging (requires proprietary Pavan AirDock). 10W Reverse Wireless Charging to power earbuds and smartwatches.
- Water & Dust Resistance: IP68 certified (submersion up to 2 meters for 45 minutes) with reinforced acoustic mesh seals.
- Biometrics: Ultrasonic 3D under-display fingerprint sensor (works with wet fingers) and advanced 3D Face Recognition.
- Audio: Quad-speaker array tuned by PavanAcoustics with Spatial Audio.
- Operating System: PavanOS 3.0 Pro with 4 years of major OS updates and 5 years of bi-monthly security updates.

## Standard Hardware Reset Instructions
If the Pavan X2 Pro is completely unresponsive:
1. Triple-press the Power Button quickly, then immediately press and hold the Volume Up Button for 8 seconds.
2. The device will deliver a distinct dual-haptic feedback vibration and reboot into the secure bootloader.
3. Release the button when the PavanTech Pro crest illuminates on the display.
""",

    "data/devices/pavan_x2_pro_troubleshooting.txt": """---
brand: PavanTech
model: Pavan X2 Pro
doc_type: troubleshooting
title: Pavan X2 Pro Troubleshooting Guide
---

# Pavan X2 Pro - Comprehensive Troubleshooting Guide

## 1. Battery, 120W HyperCharge & Wireless Charging

### Issue: 120W HyperCharge Drops to Lower Wattage
- Technical Context: The Pavan X2 Pro utilizes a dual-cell 5,000 mAh system. To maintain battery safety, 120W HyperCharge operates in two user-selectable profiles: Safe Fast and Max HyperCharge.
- Resolution Steps:
  1. Open Settings > Battery > HyperCharge Settings and ensure Boost Charging Speed is enabled. When disabled, the phone caps charging at 65W to minimize thermal generation.
  2. Inspect the GaN 120W wall adapter and the dedicated 10A Type-C to Type-C cable. Standard USB cables lack the internal pin layout for 120W dual-cell delivery and will cap at 30W.
  3. If phone temperature reaches 39°C, the power management IC switches to 80W mode automatically until temperature normalizes.

### Issue: 50W Wireless AirCharge or Reverse Charging Not Functioning
- Resolution Steps:
  1. Ensure the phone is centered on the Pavan AirDock charging coil. Alignment offset greater than 8mm prevents high-speed induction.
  2. Remove metallic cases or cases thicker than 4mm.
  3. To use Reverse Wireless Charging:
     - Go to Settings > Battery > Reverse Wireless Power.
     - Toggle the feature ON.
     - Place your Qi-certified earbuds or smartwatch directly in the center of the rear glass cover.
     - Note: Reverse charging automatically shuts off when the Pavan X2 Pro battery level drops below 25%.

## 2. LTPO Display & Ultrasonic Fingerprint Issues

### Issue: Ultrasonic Fingerprint Sensor Not Recognizing Finger
- Resolution Steps:
  1. Unlike the optical sensors on X1 and X2, the X2 Pro features a 3D Ultrasonic sensor. Standard UV-glue or thick non-certified glass screen protectors block ultrasonic sound waves. Only use PavanTech Certified Ultrasonic screen protectors.
  2. Re-register fingerprints under Settings > Security > Biometrics. Press firmly during the 3D depth-mapping calibration.
  3. The ultrasonic sensor operates even with wet or greasy fingers; however, direct screen cracks directly above the sensor will require panel replacement.

## 3. High Performance Thermal Management
- Specifications: The PavanSilicon 900 Ultra is equipped with dual vapor chambers. Normal peak gaming temperature reaches 42°C-44°C.
- Thermal Protection: If internal die temperature reaches 48°C, the device enforces Extreme Thermal Protection, capping the LTPO screen to 60Hz and reducing GPU frequency by 20%.
- Recommendation: In ambient temperatures exceeding 35°C, utilize the Pavan IceClip external cooler or switch to "Balanced Mode" in Game Space.

## 4. Water Submersion & Acoustic Membrane Drying
- IP68 Rating: Rated for 2 meters depth for 45 minutes in fresh water.
- Acoustic Membrane Protocol:
  - After water exposure, the quad speakers may sound muffled for 1 to 2 hours while water evaporates from the outer acoustic mesh.
  - Navigate to Settings > Sound & Vibration > Clear Speaker Moisture to run the automatic 60-second acoustic pulse cycle.
  - Do NOT insert needles, paper clips, or foreign tools into the speaker ports or microphone pinholes.
""",

    # ------------------ COMPANY-WIDE DOCUMENTS ------------------
    "data/company/warranty_policy.txt": """---
brand: PavanTech
model: all
doc_type: warranty
title: PavanTech Official Limited Warranty Policy
---

# PavanTech Official Global Warranty Policy

## 1. Warranty Periods by Device Model
PavanTech provides a manufacturer's limited warranty covering material defects and hardware failures originating from normal, intended use:
- Pavan Lite: 12 Months (1 Year) limited hardware warranty.
- Pavan X1: 12 Months (1 Year) limited hardware warranty.
- Pavan X2: 12 Months (1 Year) limited hardware warranty.
- Pavan X2 Pro: 24 Months (2 Years) PavanTech VIP Care warranty, including 1 free accidental screen replacement within the first 6 months of purchase.
- Bundled Accessories (Charger brick, USB cable, earphones): 6 Months coverage across all models.

## 2. What Is Covered
- Defective hardware components (internal motherboard, optical/ultrasonic fingerprint scanners, cameras, vibration motors).
- Spontaneous screen failures (vertical green/pink lines, dead pixels, digitizer failure without physical drop marks).
- Battery degradation exceeding normal wear: A battery that retains less than 80% of its original rated capacity within the first 12 months is replaced free of charge.
- Factory defects in microphones, earpieces, or stereo speakers.

## 3. What Is Excluded (Voids Warranty)
- Physical Damage: Cracked outer glass, bent chassis, dented frames, or impact fractures resulting from drops or excessive pressure.
- Liquid Damage on Non-Waterproof Models: Liquid ingress into the Pavan Lite or Pavan X1 voids all warranty coverage immediately.
- Liquid Damage Exclusions for IP68 Models (Pavan X2 & Pavan X2 Pro): Liquid damage resulting from salt water (sea/ocean), hot water, sauna steam, pool chemicals, or submersion deeper than rated limits (1.5m for X2, 2m for X2 Pro) is NOT covered.
- Unauthorized Disassembly: Devices opened, repaired, or modified by unauthorized third-party technicians or containing non-genuine parts.
- Software Modification: Unlocking the bootloader, flashing custom unofficial ROMs, or permanent bricking caused by root exploits.

## 4. How to Claim Warranty
1. Locate your proof of purchase (original bill, tax invoice, or verified IMEI registration).
2. Check warranty status online via the PavanTech Portal or by dialing *#06# to get your IMEI and entering it in the Pavan Care app.
3. Visit any Authorized PavanTech Service Center or create a Mail-in Repair ticket.
""",

    "data/company/repair_pricing.txt": """---
brand: PavanTech
model: all
doc_type: repair_pricing
title: PavanTech Out-of-Warranty Spare Parts & Repair Pricing Guide
---

# PavanTech Official Out-of-Warranty Repair Price List

All prices listed below are standard out-of-warranty replacement costs in USD ($). Prices include genuine PavanTech original spare parts and standard labor fees. Local sales tax (VAT/GST) is calculated at checkout.

Component Repair Prices:
- Front Screen / Display Assembly:
  * Pavan Lite: $45
  * Pavan X1: $85 (AMOLED 90Hz)
  * Pavan X2: $145 (1.5K AMOLED 120Hz)
  * Pavan X2 Pro: $220 (2K LTPO Curved 144Hz)

- Battery Replacement (Genuine Part + Labor):
  * Pavan Lite: $25
  * Pavan X1: $35
  * Pavan X2: $45
  * Pavan X2 Pro: $65 (Dual-Cell 120W System)

- Rear Glass / Back Panel Cover:
  * Pavan Lite: $18 (Polycarbonate)
  * Pavan X1: $30 (Glass)
  * Pavan X2: $45 (Gorilla Glass)
  * Pavan X2 Pro: $65 (Ceramic / AG Glass)

- Main Motherboard (Base Storage Tier):
  * Pavan Lite: $70
  * Pavan X1: $120
  * Pavan X2: $190
  * Pavan X2 Pro: $290

- Main Motherboard (Top Storage Tier):
  * Pavan Lite: $85
  * Pavan X1: $145
  * Pavan X2: $230
  * Pavan X2 Pro: $350

- Rear Camera Module Assembly:
  * Pavan Lite: $30
  * Pavan X1: $50
  * Pavan X2: $85 (OIS Triple Cam)
  * Pavan X2 Pro: $130 (Periscope + 50MP Sony)

- Front Selfie Camera:
  * Pavan Lite: $15
  * Pavan X1: $22
  * Pavan X2: $30
  * Pavan X2 Pro: $40

- Charging Port Sub-Board (USB-C):
  * Pavan Lite: $18
  * Pavan X1: $24
  * Pavan X2: $32
  * Pavan X2 Pro: $42

- Speaker Assembly / Earpiece:
  * Pavan Lite: $12
  * Pavan X1: $18
  * Pavan X2: $25
  * Pavan X2 Pro: $35

## Diagnostic and Inspection Fees
- Under Warranty: $0 (Free inspection and diagnosis).
- Out of Warranty (Repair Accepted): Diagnostic fee is waived when the repair is approved.
- Out of Warranty (Repair Declined): A flat $15 inspection fee applies for technician labor and diagnostic report.

## Warranty on Replaced Spare Parts
Every genuine spare part replaced at an authorized service center comes with a 90-day warranty against manufacturing defects starting from the repair pickup date.
""",

    "data/company/service_centers.txt": """---
brand: PavanTech
model: all
doc_type: service_centers
title: PavanTech Authorized Service Centers & Repair Process
---

# PavanTech Authorized Service Centers & Support Logistics

PavanTech operates a global network of certified walk-in service lounges and doorstep pickup logistics.

## 1. Primary Walk-In Hub Locations

### North America & International Flagship Hubs:
- New York Center: 450 Broadway Ave, Suite 300, New York, NY 10013. Phone: (212) 555-0140.
- San Francisco Center: 88 Market St, Floor 2, San Francisco, CA 94105. Phone: (415) 555-0188.
- Chicago Hub: 210 N Michigan Ave, Chicago, IL 60601. Phone: (312) 555-0164.
- London Center: 14 Oxford Street, London W1D 1BS, UK. Phone: +44 20 7946 0192.
- Bengaluru Tech Hub: 100 Feet Road, Indiranagar, Bengaluru, Karnataka 560038, India. Phone: +91 80 4567 8900.

## 2. Operating Hours
- Monday to Friday: 9:00 AM - 7:00 PM (Local Time).
- Saturday: 10:00 AM - 5:00 PM.
- Sunday: Closed (Emergency drop-box available at Flagship Hubs).

## 3. Repair Turnaround Times
- Quick-Fix Service (Screen & Battery Replacement): 90 minutes to 2 hours for walk-in appointments booked in advance.
- Complex Hardware Repairs (Motherboard / Water Damage Assessment): 24 to 72 business hours.
- Mail-in Logistics Turnaround: 5 to 7 business days door-to-door (including complimentary insured shipping).

## 4. Mail-In Repair Process
If you do not live near an authorized service center:
1. Visit support.pavantech.com/mail-in or contact customer support via chat/call.
2. Provide your phone model, IMEI number, and fault description.
3. You will receive a prepaid, insured shipping label and packing box via email within 2 hours.
4. Back up your data and remove PIN/passwords or enable Maintenance Mode (Settings > Security > Maintenance Mode) so technicians cannot access private photos or chats.
5. Drop off the package at any authorized courier depot. You can track live repair progress via your ticket ID.
""",

    "data/company/faq.txt": """---
brand: PavanTech
model: all
doc_type: faq
title: PavanTech Frequently Asked Questions (FAQ)
---

# PavanTech Customer Support - Frequently Asked Questions

## General Questions

### Q1: What models does PavanTech offer?
PavanTech currently manufactures four smartphone models:
1. Pavan Lite - Value-focused endurance phone with 5,000 mAh battery and 18W charging.
2. Pavan X1 - Balanced mid-ranger with 90Hz AMOLED display and 33W FastCharge.
3. Pavan X2 - Flagship with 120Hz AMOLED, IP68 water resistance, and 67W TurboCharge.
4. Pavan X2 Pro - Ultra-premium flagship with 144Hz LTPO display, IP68, 120W HyperCharge, and 50W wireless AirCharge.

### Q2: How do I back up my device before repair or reset?
- Open Settings > System > Backup & Restore.
- Select Pavan Cloud Backup to back up contacts, messages, call logs, and device settings automatically.
- For photos, videos, and large documents, connect your phone to a computer via USB cable (select File Transfer / MTP mode) or use Google Drive / OneDrive.
- Before submitting your device to a service center, enable Maintenance Mode (Settings > Security > Maintenance Mode) which hides your personal data while allowing technicians to run hardware diagnostic tools.

### Q3: Which PavanTech devices support eSIM?
- Pavan Lite: Physical Dual SIM only (Nano-SIM). No eSIM support.
- Pavan X1: Physical Dual SIM only (Nano-SIM). No eSIM support.
- Pavan X2: Supports 1 Physical Nano-SIM + 1 eSIM, or 2 Physical Nano-SIMs.
- Pavan X2 Pro: Supports Dual eSIM (active simultaneous) or 1 Physical Nano-SIM + 1 eSIM.

### Q4: What is the official PavanOS update commitment?
- Pavan Lite: 1 major Android OS upgrade, 2 years of quarterly security patches.
- Pavan X1: 2 major Android OS upgrades, 3 years of bi-monthly security patches.
- Pavan X2: 3 major Android OS upgrades, 4 years of monthly security patches.
- Pavan X2 Pro: 4 major Android OS upgrades, 5 years of monthly security patches.

### Q5: Can I use third-party chargers with my PavanTech phone?
Yes. All PavanTech smartphones adhere to universal USB-PD (Power Delivery) standards:
- Pavan Lite: Negotiates standard 5V/2A (10W) or 9V/2A (18W).
- Pavan X1: Charges up to 15W-18W on standard USB-PD chargers; full 33W requires the official PavanTech 33W charger.
- Pavan X2: Reaches up to 27W-45W on standard USB-PD PPS adapters; maximum 67W requires the official TurboCharge adapter.
- Pavan X2 Pro: Charges up to 45W-65W on USB-PD PPS chargers; maximum 120W HyperCharge requires the official PavanTech 120W GaN adapter and 10A cable.

### Q6: How does the PavanTech Trade-In Program work?
Customers can trade in any functional PavanTech or approved third-party smartphone during purchase for instant credit towards a new Pavan device. Trade-in valuation is assessed based on screen condition, body scratches, and battery health grade.
"""
}

def create_documents():
    print("Generating PavanTech knowledge base documents (.txt)...")
    count = 0
    for file_path, content in DOCUMENTS.items():
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        print(f"  [+] Created: {file_path}")
        count += 1
    print(f"\nSuccessfully generated {count} knowledge base documents as .txt!")

if __name__ == "__main__":
    create_documents()

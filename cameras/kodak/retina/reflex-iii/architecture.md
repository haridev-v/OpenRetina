# System architecture — Retina Reflex III / type 041

Status: provisional desk reconstruction. Sources S01–S04 in [source register](../../../../research/SOURCES.md). Production variants must be identified from specimens. This document is not a repair instruction.

## Functional decomposition

| ID | Subsystem | Inputs / outputs | Critical interfaces |
|---|---|---|---|
| FT | Film transport | Lever motion → film advance, counter and cocking input | Film rails, sprocket, take-up clutch, rewind, interlocks |
| CK | Cocking and release | Lever work → stored spring energy; release command → sequence | Rack/pinion, cams, shutter shafts, mirror/cap linkages |
| RF | Reflex viewing and film protection | Spring/linkage → mirror and capping plate positions | Mirror stop, screen, cap clearance, light seal, shutter guard |
| SH | Leaf shutter and timing | Cocking/release, speed setting → optical transmission vs time | Blade drive, escapement, flash contact, body mount |
| AP | Aperture and exposure settings | Setting wheel, lens aperture coupling → diaphragm position | Lens interface, constant-exposure coupling, travel stops |
| ME | Meter coupling | Light + speed/aperture/film-speed settings → indication | Selenium cell, movement, cord/drums/pulleys, calibration |
| OP | Optics and focusing | Scene, focus setting → image at film and screen | Lens seat, helicoid, film plane, screen/prism, mount lock |
| ST | Chassis and covers | Loads/environment → datums, rigidity and protection | Gear housing, fasteners, shims, seals |

## Conceptual state machine

```mermaid
stateDiagram-v2
    [*] --> Exposed
    Exposed --> Cocking: advance permitted
    Cocking --> Viewing: film advanced / cap seated / shutter cocked and open
    Viewing --> Closing: release
    Closing --> Clearing: viewing shutter closed / diaphragm stops down
    Clearing --> Exposure: mirror and cap clear / release guard satisfied
    Exposure --> Exposed: exposure ends
    Cocking --> Fault: incomplete travel or abnormal force
    Closing --> Fault: incomplete actuation
    Clearing --> Fault: clearance guard not satisfied
    Exposure --> Fault: incomplete closure
    Fault --> [*]: stop testing; diagnose
```

This is a proposed logical model based on the museum's observed sequence, not validated exact kinematic timing. Some events overlap. During cocking, film protection must be restored before the viewing shutter opens; during exposure, the film path must be clear and aperture appropriately set. The cap and mirror do not need to be identical in motion. Confirm actual guards on the specimen and against service literature. No forced cycling when a guard fails.

## Interface contracts to reconstruct

| Interface | Required observations / parameters | Failure implication |
|---|---|---|
| FT→CK | Rack displacement vs lever angle, torque envelope, mesh geometry, terminal stops | Stripping, incomplete cocking, film misadvance |
| CK→RF→SH | Event thresholds, clearances, latch states, travel and timing margins | Exposure blocked or fogged; collision |
| AP→SH/OP | Aperture ring/actuator travel, spring force, coupling backlash | Exposure error, aperture sticking |
| AP→ME | Cord routing, drum radius, travel, pretension, indication vs settings | Calibration shift, binding |
| OP→ST | Lens seat/film plane datum, flatness, seating, retention | Focus or field tilt, dropped lens |
| RF→OP | Mirror stop angle, screen position, shims | Viewfinder focus differs from film |
| SH→flash | Contact state vs exposure and mode | Mis-synchronisation; test with safe low-voltage sensing only |

Inventory each part by project ID, observed original part number if verified, specimen/revision, quantity, interfaces and source. The [parts register](parts.csv) is a seed list of subsystem features, not an original BOM. No dimensions or compatibility asserted. Use distinct as-found, reconstructed nominal and proposed designs.

## Historical design reconstruction questions

What are the actual mechanical state guards? Where are tolerance adjustments intentional? What component prevents back-drive? How does the winding action allocate energy across film transport, shutter and reflex components? Does rack damage originate at the tooth, mating pinion, guide clearance or downstream seizure? Which manufacturing features are purposeful versus artefacts of production? How sensitive are meter and viewfinder alignment to dimensional changes? These are open questions, not established defects.

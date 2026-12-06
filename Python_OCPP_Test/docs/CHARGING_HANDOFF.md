# Charging prototype — plan and results

**Start the simulator** from `Python_OCPP_Test` in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_all.ps1
```

The launcher uses `python` and `java` from `PATH`. If Windows picks Java 8 or the wrong Python, put the installed Java 21 and project environment first in the same shell:

```powershell
$env:Path = "C:\Program Files\Eclipse Adoptium\jdk-21.0.4.7-hotspot\bin;$((Get-Location).Path)\.venv\Scripts;$env:Path"
```

The launcher opens the [custom dashboard](../web/index.html) for charging controls and session history. The [official OpenEMS UI](http://localhost:4200) is separate; both use the same OpenEMS Edge instance.

## Planned and implemented

| Milestone | What we built |
|---|---|
| Session history and solar accounting | SQLite stores OCPP sessions and the samples used to estimate PV/grid energy. The dashboard shows delivered energy, estimates, coverage, and any unattributed energy. OpenEMS still stores the chart history. |
| Instant and PV-assisted | **Sofortladen** and **PV-unterstützt** use the existing OpenEMS EVCS controller. PV-assisted allows grid power to meet the charging minimum; it is not surplus-only. A manual OCPP limit takes priority until **Automatik (OpenEMS)** is selected. |
| Ready by Departure | **Zielladen bis Abfahrt** takes an additional kWh target, a departure time, and a scripted PV forecast. It waits for sunnier windows when possible and uses the grid when waiting would put the target at risk. The target is a minimum, not a cutoff: the vehicle can continue charging. |

## What we verified

- Session records survive a restart; duplicate events do not create extra sessions, and missing PV data is not counted as grid consumption.
- Simulator tests measured about 10 A in Instant mode, 6 A with 500 W PV, and 15 A with a separate 3,500 W simulated PV input. Manual override and return to automatic worked.
- The live dashboard paused and resumed charging through OpenEMS/OCPP and kept charging after the target. In one scripted A/B test, both strategies met the same target; modeled grid energy at the target was **1,035 Wh Instant vs. 675 Wh Ready by Departure**. This is not a hardware result.

**Current limits:** Keep the custom dashboard open during a departure plan. Use **Plan aufheben** before closing it; otherwise the last OpenEMS command, including a pause, remains in effect. The physical Wattpilot has not been tested with these changes. Work is on `feature/charging-sessions`.

See the [README](../README.md) for setup and test commands.

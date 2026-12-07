# Echtbetrieb: startet nur OCPP-Server, OpenEMS und Weboberflaeche - ohne Wallbox-Simulator
# und ohne PV-Simulator. Die Wallbox verbindet sich selbst mit Port 9000.
#
# OpenEMS nutzt dafuer eine eigene Konfiguration (openems\config-echt), die beim ersten Start
# aus openems\config erzeugt wird. Angegebene Geraete werden dort gespeichert, spaeter reicht .\start.ps1
#
# Aufruf:  .\start.ps1                                             (noch ohne PV-Messung)
#          .\start.ps1 -Pv fronius -PvIp 192.168.88.20             (Fronius-Wechselrichter, Modbus TCP)
#          .\start.ps1 -Pv opendtu -PvIp 192.168.88.21             (Hoymiles ueber OpenDTU)
#          .\start.ps1 -Pv shelly -PvIp 192.168.88.22              (Shelly Plus Plug S an der PV)
#          .\start.ps1 -Netz fronius -NetzIp 192.168.88.20         (Fronius Smart Meter)
#          .\start.ps1 -Netz shelly -NetzIp 192.168.88.23          (Shelly Pro 3EM)
#          .\start.ps1 -Netz berechnet                             (Netz = Wallbox - PV)
#          .\start.ps1 -OpenEms 192.168.1.50:8075                  (anderes OpenEMS, lokales startet nicht)
param(
    [ValidateSet("", "fronius", "opendtu", "shelly")][string]$Pv = "",
    [string]$PvIp = "",
    [ValidateSet("", "fronius", "shelly", "berechnet")][string]$Netz = "",
    [string]$NetzIp = "",
    [string]$OpenEms = ""
)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$config = Join-Path $PSScriptRoot "openems\config-echt"

if ($Pv -and -not $PvIp) { throw "Zu -Pv fehlt -PvIp." }
if ($Netz -and $Netz -ne "berechnet" -and -not $NetzIp) { throw "Zu -Netz fehlt -NetzIp." }

function Find-Component($id) {
    Get-ChildItem $config -Recurse -Filter *.config | Where-Object { (Get-Content $_.FullName) -contains "id=`"$id`"" }
}
# Legt eine OpenEMS-Komponente an und ersetzt eine vorhandene mit derselben ID
function Set-Component($factory, $id, $properties) {
    Find-Component $id | Remove-Item
    $dir = Join-Path $config $factory.Replace(".", "\")
    New-Item -ItemType Directory -Force $dir | Out-Null
    $lines = @("service.factoryPid=`"$factory`"", "service.pid=`"$factory.$id`"", "id=`"$id`"", "enabled=B`"true`"") + $properties
    Set-Content -Path (Join-Path $dir "$id.config") -Value $lines -Encoding ascii
}

if (-not (Test-Path $config)) {
    Copy-Item (Join-Path $PSScriptRoot "openems\config") $config -Recurse
    Remove-Item (Join-Path $config "Simulator"), (Join-Path $config "Meter") -Recurse -Force
}

if ($Pv -eq "fronius") {
    Set-Component "Bridge.Modbus.Tcp" "modbus0" @("ip=`"$PvIp`"", "port=I`"502`"")
    Set-Component "PV-Inverter.Fronius" "meter1" @("alias=`"PV`"", "modbus.id=`"modbus0`"", "modbusUnitId=I`"1`"", "readOnly=B`"true`"")
} elseif ($Pv -eq "opendtu") {
    Set-Component "Meter.OpenDTU" "meter1" @("alias=`"PV`"", "ipAddress=`"$PvIp`"", "phase=`"L1`"")
} elseif ($Pv -eq "shelly") {
    Set-Component "IO.Shelly.Plus.PlugS" "meter1" @("alias=`"PV`"", "ip=`"$PvIp`"", "type=`"PRODUCTION`"", "phase=`"L1`"")
}

if ($Netz -eq "fronius") {
    Set-Component "Bridge.Modbus.Tcp" "modbus1" @("ip=`"$NetzIp`"", "port=I`"502`"")
    Set-Component "Meter.Fronius" "meter0" @("alias=`"Netz`"", "type=`"GRID`"", "modbus.id=`"modbus1`"", "modbusUnitId=I`"240`"")
} elseif ($Netz -eq "shelly") {
    Set-Component "IO.Shelly.Pro3EM" "meter0" @("alias=`"Netz`"", "type=`"GRID`"", "ip=`"$NetzIp`"")
} else {
    # Berechneter Netzzaehler, solange kein echter eingerichtet ist
    $grid = Find-Component "meter0"
    if ($Netz -eq "berechnet" -or -not $grid -or (Get-Content $grid.FullName) -match "Meter.Virtual.Subtract") {
        $sub = if (Find-Component "meter1") { "meter1" } else { "" }
        Set-Component "Meter.Virtual.Subtract" "meter0" @("alias=`"Netz (berechnet)`"", "type=`"GRID`"",
            "minuend.id=`"evcs0`"", "subtrahends.ids=[`"$sub`"]", "addToSum=B`"true`"")
    }
}
if (-not (Find-Component "meter1")) { Write-Warning "Noch keine PV-Messung eingerichtet (siehe -Pv). PV wird nicht angezeigt." }

function Test-Port($port) {
    $c = New-Object Net.Sockets.TcpClient
    try { $c.Connect("127.0.0.1", $port); $true } catch { $false } finally { $c.Dispose() }
}
function Wait-Port($port, $name, $timeoutSec) {
    Write-Host "Warte auf $name (Port $port) ..." -NoNewline
    for ($i = 0; $i -lt $timeoutSec; $i++) {
        if (Test-Port $port) { Write-Host " bereit nach $i s"; return }
        Start-Sleep 1
    }
    throw "$name ist nach $timeoutSec s nicht erreichbar."
}
function Start-Window($title, $command) {
    Start-Process powershell -WorkingDirectory $PSScriptRoot -ArgumentList "-NoExit", "-Command",
        "`$Host.UI.RawUI.WindowTitle = '$title'; $command"
}

if ((Test-Port 9000) -or (-not $OpenEms -and (Test-Port 8075))) {
    throw "Port 9000 oder 8075 ist belegt - laeuft schon eine Sitzung? Bitte zuerst beenden."
}

# Echte Daten getrennt von den simulierten speichern (logs\echt)
$server = "`$env:WATTPILOT_DATA = '$PSScriptRoot\logs\echt'; "
if ($OpenEms) { $server += "`$env:OPENEMS_URL = 'ws://$OpenEms'; " }
Start-Window "1 OCPP-Server" ($server + "python OCPP.py")
Wait-Port 9000 "OCPP-Server" 30

if (-not $OpenEms) {
    Start-Window "2 OpenEMS" "& '.\openems\start.ps1' -Config config-echt -Data data-echt"
    Wait-Port 8075 "OpenEMS" 300
}

Start-Process (Join-Path $PSScriptRoot "web\index.html")
Write-Host "Gestartet. Die Wallbox verbindet sich selbst mit ws://<IP-dieses-Rechners>:9000/..."
if ($OpenEms) { Write-Host "In der Oberflaeche unter 'Verbindung' die OpenEMS-Adresse $OpenEms eintragen." }

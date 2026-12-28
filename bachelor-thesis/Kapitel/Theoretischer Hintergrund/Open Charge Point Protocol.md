---
status: Textentwurf
autor: Alex
seitenziel: 4
---
# Open Charge Point Protocol
[[Schreibplan Alex]] · [[OCPP]] · [[OpenEMS]]

## Ziel und Abgrenzung
Wie wird aus einer Ladeentscheidung eine überprüfbare Vorgabe? Die Wahl der Version und den Python-Code getrennt behandeln.

## Gliederung und Stichpunkte
- Motivation: Interoperabilität und Herstellerabhängigkeit aus Sicht der Betreiber, keine Chronologie.
- Rollen: Charge Point und Central System. Wo endet die Kommunikation mit dem Fahrzeug?
- JSON über WebSocket: Anfrage, zugehörige Antwort und Fehler anhand einer Nachrichten-ID erklären.
- Vom Verbindungsaufbau zur Transaktion: BootNotification, StartTransaction, MeterValues und StopTransaction einordnen.
- Smart Charging: Gültigkeit und Einheit eines Ladeprofils erklären. Antwort und Messung gegenüberstellen.
- Grenzen: unterstützte Funktionen, Messintervall und Schutz der Verbindung unterscheiden.

## Quellen und Projektbezug
- [[Prakash (2026) - Interoperabilität im häuslichen Energiemanagement|Prakash et al. (2026)]] · PDF-S. 4 und 6 (Integrationsaufwand), PDF-S. 11 (*Proprietary Protocols*). Die PDF-Zählung schließt die Titelseiten der archivierten Fassung ein.
- [[Kirchner (2024) - Interoperabilität an den Grenzen von OCPP|Kirchner (2024)]] · S. 1, Abstract und Einleitung.
- [[Open Charge Alliance (2017) - OCPP 1.6 – Rollen, Ladeprofile und Messwerte|Open Charge Alliance (2017)]] · [OCPP 1.6, Edition 2 FINAL](../../../Theorie/OCPP_Quellen/ocpp-1.6%20edition%202.pdf), gedruckte Seitenzählung.
- [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|Open Charge Alliance (2015)]] · OCPP-J 1.6, gedruckte Seitenzählung.
- [[Fielding (2022) - HTTP und das Anfrage-Antwort-Prinzip|Fielding et al. (2022)]] · RFC 9110, S. 19, Abschn. 3.3–3.4.
- [[Loreto (2011) - Polling zwischen Wartezeit und Kommunikationsaufwand|Loreto et al. (2011)]] · RFC 6202, S. 4, Abschn. 2.1, direktes Zitat zum Polling-Intervall.
- [[Fette (2011) - WebSocket und bidirektionale Kommunikation|Fette & Melnikov (2011)]] · RFC 6455, S. 4–5 und 11.
- [[Bergner (2025) - Regelverzögerungen beim PV-Überschussladen|Bergner et al. (2025)]] · S. 3, nach Abb. 2: Bewölkung, Regelverzögerungen und Schwingungen.
- [[Fronius (2026) - Wattpilot Flex einrichten und OCPP aktivieren|Fronius (2026)]] · S. 62 und 65–66: Betriebsarten, Netzbezug und Batteriespeicher. Das Beispiel im Text ist kein Messergebnis des Prototyps.

[[Technische Grundlagen#OCPP 1.6|OCPP 1.6 - Vom Profil zum Messwert]] · [[Belegstellen#M02|M02 - O16 - OCPP]] · [[Belegstellen#M03|M03 - O16 - OCPP]]

## Abbildung oder Tabelle
Sequenzdiagramm mit getrennten Zeitpunkten für Profil, Antwort und ersten passenden Messwert.

## Textentwurf

### Motivation und Bedeutung der Interoperabilität

Die flexible Steuerung elektrischer Verbraucher kann dazu beitragen, Energiekosten zu senken. Dazu müssen die beteiligten Geräte und Systeme zuverlässig und sicher miteinander kommunizieren. Fehlen gemeinsame Standards, müssen Entwickler die Schnittstellen für jede Kombination aus Gerät und Plattform einzeln implementieren und pflegen. Der damit verbundene Aufwand erschwert es, weitere Geräte einzubinden und die flexible Steuerung des Energieverbrauchs auf größere Systeme auszuweiten (Prakash et al., 2026, PDF-S. 4 und 6).

Hersteller dokumentieren proprietäre Kommunikationsprotokolle häufig nur eingeschränkt oder gar nicht öffentlich. Dadurch können sich die Markteintrittsbarrieren für neue Anbieter erhöhen und Abhängigkeiten von einzelnen Herstellern entstehen. Eine solche Bindung an einen Anbieter wird als *Vendor Lock-in* bezeichnet (Prakash et al., 2026, PDF-S. 11). Für Betreiber von Ladeinfrastruktur kann dies bedeuten, dass sie Ladestationen anderer Hersteller nur mit zusätzlichem Aufwand in ihr bestehendes Verwaltungssystem einbinden können. Das betrifft sowohl die Erweiterung der Ladeinfrastruktur als auch den Austausch einzelner Ladestationen.

Auch für die Nutzer spielt die Interoperabilität eine Rolle. Kirchner (2024, S. 1) sieht in der uneinheitlichen Ladeerfahrung ein Hindernis für die breite Akzeptanz von Elektrofahrzeugen.

### Kommunikation zwischen Ladestation und zentralem System

Das Open Charge Point Protocol (OCPP) soll die Interoperabilität in der Ladeinfrastruktur verbessern, indem es den Nachrichtenaustausch zwischen Ladestation und zentralem Verwaltungssystem standardisiert. Die Spezifikation unterscheidet in Version 1.6 zwei Rollen: Als *Charge Point* bezeichnet sie die physische Ladestation mit einem oder mehreren Ladeanschlüssen. Das *Central System* verwaltet die Ladestationen und hält unter anderem die Informationen bereit, die für die Autorisierung der Nutzer erforderlich sind. OCPP beschreibt damit die Schnittstelle zwischen Ladestation und Verwaltungssystem, nicht die Kommunikation zwischen Ladestation und Fahrzeug (Open Charge Alliance, 2017, S. 4 f. und 8).

### Funktionsumfang und Grenzen der Interoperabilität

Die Verwendung eines einheitlichen Kommunikationsprotokolls gewährleistet nicht, dass alle Ladestationen denselben Funktionsumfang bieten. OCPP 1.6 fasst Funktionen und die zugehörigen Nachrichten in sogenannten *Feature Profiles* zusammen. Nur das *Core Profile* ist verpflichtend. Weitere Funktionsprofile wie *Smart Charging* oder *Reservation* sind optional (Open Charge Alliance, 2017, S. 9 f.).

Darüber hinaus ermöglicht OCPP den Austausch herstellerspezifischer Daten und Nachrichten, deren Inhalt die Spezifikation nicht festlegt. Auf diesem Weg können Hersteller von Ladestationen und Verwaltungssystemen zusätzliche Funktionen miteinander vereinbaren (Open Charge Alliance, 2017, S. 19, Abschn. 3.12). Aus der unterstützten OCPP-Version allein lässt sich daher beispielsweise nicht ableiten, ob eine Ladestation Ladeprofile zur Leistungsbegrenzung verarbeiten kann.

### Kommunikation über WebSocket

Das Hypertext Transfer Protocol (HTTP) basiert auf einem Anfrage-Antwort-Prinzip, bei dem der Client eine Anfrage an den Server übermittelt und dieser mit einer entsprechenden Antwort reagiert (Fielding et al., 2022, S. 19). Um regelmäßig aktuelle Informationen vom Server zu erhalten, kann der Client in festgelegten Zeitabständen Anfragen senden. Dieses Verfahren wird als Polling bezeichnet (Loreto et al., 2011, S. 4).

Eine Alternative dazu bietet das WebSocket-Protokoll. Dabei handelt es sich um ein eigenständiges, auf dem Transmission Control Protocol (TCP) aufbauendes Kommunikationsprotokoll, das eine bidirektionale Kommunikation über eine einzelne TCP-Verbindung ermöglicht. Nach erfolgreichem Verbindungsaufbau können beide Kommunikationspartner unabhängig voneinander Nachrichten versenden, ohne auf eine vorherige Anfrage der Gegenstelle angewiesen zu sein (Fette & Melnikov, 2011, S. 4–5 und 11).

### Bedeutung für das dynamische Lademanagement

„The polling frequency depends on the latency that the client can tolerate in retrieving updated information from the server“ (Loreto et al., 2011, S. 4).

Bei der dynamischen Anpassung der Ladeleistung an die verfügbare Photovoltaikleistung ergibt sich beim periodischen Polling somit ein Zielkonflikt zwischen Reaktionsgeschwindigkeit und Kommunikationsaufwand. Eine Verkürzung des Abfrageintervalls reduziert zwar die mögliche Wartezeit bis zur Übermittlung einer neuen Vorgabe, erhöht jedoch gleichzeitig die Anzahl der Anfragen. Insbesondere bei einer steigenden Anzahl angeschlossener Ladestationen kann dies zu einer erhöhten Netzwerk- und Serverbelastung führen (Loreto et al., 2011, S. 4).

Eine besondere Herausforderung stellen kurzfristige Schwankungen der verfügbaren Photovoltaikleistung dar. Sowohl Veränderungen des Haushaltsverbrauchs als auch Schwankungen der Photovoltaikleistung infolge vorbeiziehender Wolken können innerhalb weniger Sekunden auftreten (Bergner et al., 2025, S. 3). Eine zuvor übermittelte Stromvorgabe kann dadurch bereits nach kurzer Zeit vom tatsächlich verfügbaren Leistungsüberschuss abweichen.

Wird beispielsweise der Ladestrom aufgrund einer vorübergehenden Bewölkung reduziert und steigt die Photovoltaikleistung noch vor der nächsten Abfrage wieder an, bleibt die reduzierte Stromvorgabe zunächst bestehen. Der erneut verfügbare Leistungsüberschuss kann dadurch nicht vollständig für das Laden des Elektrofahrzeugs genutzt werden. Im umgekehrten Fall kann eine verzögerte Reduzierung des Ladestroms einen unerwünschten Netzbezug oder, abhängig von der Betriebsstrategie, eine Entladung des Batteriespeichers verursachen. Die Möglichkeit eines Netzbezugs bei fortgesetztem Laden sowie die Berücksichtigung eines vorhandenen Batteriespeichers werden auch in der Dokumentation des Fronius Wattpilot Flex beschrieben (Fronius, 2026, S. 62 und 65–66).

Durch die Verwendung von WebSocket kann das zentrale Verwaltungssystem eine geänderte Stromvorgabe unmittelbar nach der entsprechenden Regelentscheidung übermitteln, ohne auf die nächste Anfrage der Ladestation warten zu müssen (Fette & Melnikov, 2011, S. 4–5; Open Charge Alliance, 2015, S. 15).

### Grenzen der Reaktionsgeschwindigkeit

Durch den Einsatz von WebSocket entfällt zwar die durch das periodische Polling verursachte Wartezeit, eine verzögerungsfreie Anpassung des tatsächlichen Ladestroms ist dadurch jedoch nicht gewährleistet.

Bereits die Erfassung einer veränderten Leistungsbilanz durch die eingesetzte Messtechnik sowie die anschließende Übertragung der Messwerte an das Energiemanagementsystem benötigen Zeit. Hinzu kommen die Verarbeitung der Messwerte, die Berechnung einer neuen Stromvorgabe und deren Übermittlung an die Ladestation. Die Ladestation muss die empfangene Vorgabe anschließend umsetzen und dem Elektrofahrzeug den maximal zulässigen Ladestrom signalisieren. Bei der Wechselstromladung kann dies über das sogenannte Control-Pilot-Signal erfolgen (Open Charge Alliance, 2017, S. 24 und 26).

Neben den technisch bedingten Verzögerungen können auch bewusst gewählte Verzögerungen innerhalb der Regelung auftreten. Kurzfristige Schwankungen der Photovoltaikleistung könnten andernfalls zu häufigen Anpassungen des Ladestroms oder wiederholten Unterbrechungen des Ladevorgangs führen. Bergner et al. (2025, S. 3) weisen darauf hin, dass bei den untersuchten Systemen Regelverzögerungen im Minutenbereich auftreten können, um Schwingungen der Laderegelung zu vermeiden.

Für die Bewertung eines dynamischen Lademanagements ist daher nicht ausschließlich die Übertragungsgeschwindigkeit des verwendeten Kommunikationsprotokolls entscheidend. Vielmehr ist die gesamte Reaktionskette von der Erfassung einer veränderten Leistungsbilanz bis zur tatsächlichen Anpassung des Ladestroms zu berücksichtigen.

### Verbindungsaufbau und Registrierung

Bei der JSON-basierten Variante von OCPP 1.6 (OCPP-J) erfolgt die Kommunikation über WebSocket. Die Ladestation initiiert als WebSocket-Client die Verbindung zum zentralen Verwaltungssystem, das als WebSocket-Server fungiert. Während des WebSocket-Handshakes vereinbaren beide Seiten das zu verwendende Subprotokoll, beispielsweise `ocpp1.6`. Anschließend können sowohl die Ladestation als auch das zentrale System Anfragen über dieselbe Verbindung senden (Open Charge Alliance, 2015, S. 6–10).

Nach jedem Start oder Neustart übermittelt die Ladestation mit der Nachricht `BootNotification.req` Informationen über ihre Gerätekonfiguration. Die Angaben zum Hersteller und zum Modell sind verpflichtend. Die Ladestation kann zusätzlich beispielsweise ihre Seriennummer und Firmwareversion übermitteln. Das zentrale System antwortet mit einer `BootNotification.conf`. Diese enthält die aktuelle Systemzeit, ein Zeitintervall und den Registrierungsstatus. Akzeptiert das zentrale System die Ladestation (`Accepted`), legt das Intervall den zeitlichen Abstand zwischen den Heartbeat-Nachrichten fest. Steht die Entscheidung noch aus (`Pending`) oder wurde die Registrierung abgelehnt (`Rejected`), gibt das Intervall die Mindestwartezeit bis zum nächsten Registrierungsversuch an (Open Charge Alliance, 2017, S. 32 f.).

### Smart Charging und Überprüfung der Stromvorgabe

Unterstützt die Ladestation die in OCPP 1.6 eingeführte Funktion *Smart Charging*, kann das zentrale System ihr ein Ladeprofil übermitteln. Die Ladestation meldet daraufhin zurück, ob sie die Nachricht erfolgreich verarbeiten konnte. Selbst bei einer positiven Rückmeldung können weitere Einschränkungen dazu führen, dass die Ladestation den vorgegebenen Zeitplan nicht exakt einhält (Open Charge Alliance, 2017, S. 8 und 70, Abschn. 6.43–6.44).

Ein Beispiel verdeutlicht die Grenze dieser Rückmeldung: Bezieht ein Fahrzeug bereits vor der Begrenzung 8 A und senkt das zentrale System die Stromobergrenze von 16 A auf 10 A, kann der Bezug unverändert bei 8 A bleiben. Aus diesem Messwert allein lässt sich daher nicht ableiten, ob die Ladestation das Stromangebot reduziert hat. Für die Auswertung sind zwei Messgrößen zu unterscheiden: `Current.Offered` bezeichnet den maximal angebotenen Strom, `Current.Import` den momentan zum Fahrzeug fließenden Strom (Open Charge Alliance, 2017, S. 86).

## Offene Fragen
- [x] Frage 5 bis 5c: WebSocket, Polling und Grenzen der Reaktionsgeschwindigkeit am Beispiel wechselnder Bewölkung ausgearbeitet.
- [ ] **Nächster Einstieg – Frage 6: Nachrichtenaufbau.** Woran erkennt das zentrale System, zu welcher Anfrage eine Antwort der Ladestation gehört? Lesestelle: [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|OCPP-J 1.6, S. 10–13]].
- [ ] Später: Reaktionskette als Diagramm darstellen, nachdem der tatsächliche Signalweg geklärt ist. Prüfen, ob die ausführliche Betrachtung besser in [[Lademanagement und Regelung]] passt.
- [x] Begriffe „Ladestation“ und „zentrales System“ mit Susi abstimmen.
- [ ] Beim Ausbau des Kapitels prüfen, ob das Rechenbeispiel direkt beim Einstieg oder im Abschnitt zu Smart Charging besser passt. Es ist kein Messergebnis.

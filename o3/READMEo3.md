# Övning 3 – AV/EDR malware test med Python (Windows)

## Beskrivning
I denna övning har jag testat hur ett antivirusprogram reagerar på en känd malware-signatur genom att använda ett Python-script i en Windows-miljö. Scriptet skapar en så kallad EICAR-testfil, som är helt ofarlig men används för att testa om antivirus fungerar korrekt.

Syftet med övningen är att få en praktisk förståelse för hur antivirus- beter sig i verkligheten och hur dom reagerar olika beroende på miljö och konfiguration.

---

## Hur scriptet fungerar
Python-scriptet (`av-test.py`) gör följande:

1. Kontrollerar vilket operativsystem det körs på  
2. Avbryter körningen om systemet inte är Windows  
3. Skapar en textfil som innehåller EICAR-teststrängen  
4. Väntar några sekunder för att ge antivirus möjlighet att reagera  
5. Kontrollerar om filen fortfarande finns kvar och om innehållet kan läsas  

Beroende på om filen tas bort, låses eller fortfarande är läsbar skriver scriptet ut tydlig information i terminalen.

---

## Problem och avvikelser som uppstod
Under testet användes **AVG Antivirus** som primär antiviruslösning istället för Windows Defender.

Ett problem som uppstod var att AVG inte reagerade automatiskt på EICAR-testfilen när den:
- skapades via Python-scriptet  
- flyttades till andra kataloger (t.ex. Downloads)  
- lästes av scriptet  

Trots att EICAR-strängen var korrekt och att scriptet fungerade som förväntat, sattes filen varken i karantän eller togs bort automatiskt av AVG.

---

## Analys av beteendet
Detta beteende verkar bero på att AVG i den aktuella konfigurationen:

- litar på processen `python.exe`  
- inte utför aggressiv real-time scanning på lokalt skapade textfiler  
- i högre grad reagerar vid manuella eller schemalagda scanningar  

Detta visar att antivirusprogram kan bete sig olika beroende på leverantör, filtyp och kontext, och att en känd signatur inte alltid blockeras direkt vid filskrivning.

---

## Verifiering
För att ändå verifiera att antiviruset känner igen EICAR-testfilen genomfördes en manuell scanning av filen via AVG:s gränssnitt. Vid manuell scanning identifierades filen som skadlig och hanterades av antivirusprogrammet.

Skärmbild på detta finns bifogad i repositoryt som bevis på detektion.

---

## Slutsats
Övningen visar att:
- Python-scriptet fungerar korrekt  
- EICAR-testfilen skapas på rätt sätt  
- Antivirus- och EDR-lösningar kan reagera olika beroende på konfiguration  
- Avsaknad av automatisk blockering inte nödvändigtvis betyder att skyddet är trasigt  

Detta gav en bra praktisk förståelse för hur antivirus fungerar i verkliga miljöer och vikten av att analysera och dokumentera säkerhetsbeteenden snarare än att bara förvänta sig ett specifikt resultat.

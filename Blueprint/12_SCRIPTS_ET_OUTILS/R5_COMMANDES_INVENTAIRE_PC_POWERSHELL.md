# Inventaire du PC — commandes PowerShell en lecture seule

**Mise à jour :** 27 octobre 2026  
**Objet :** recueillir les caractéristiques nécessaires pour choisir un environnement R5 (PC local ou, si autorisé, notebook hébergé).  
**Ces commandes interrogent la configuration locale seulement : elles n’installent rien, ne téléchargent rien, ne lisent aucun dataset et n’entraînent aucun modèle.** Lancer PowerShell normal, sans « Exécuter en tant qu’administrateur ».

## 1. Version de PowerShell et Windows

```powershell
$PSVersionTable.PSVersion

Get-CimInstance -ClassName Win32_OperatingSystem |
    Select-Object Caption, Version, BuildNumber, OSArchitecture
```

## 2. Fabricant, modèle et mémoire totale

```powershell
Get-CimInstance -ClassName Win32_ComputerSystem |
    Select-Object Manufacturer, Model, SystemType,
        @{Name='RAM_GB'; Expression={[math]::Round($_.TotalPhysicalMemory / 1GB, 2)}}
```

`Manufacturer` et `Model` donnent le modèle système tel que Windows le connaît. `SystemType` indique généralement `x64-based PC` ou `x86-based PC`.

## 3. Processeur

```powershell
Get-CimInstance -ClassName Win32_Processor |
    Select-Object Name, Manufacturer, NumberOfCores,
        NumberOfLogicalProcessors, MaxClockSpeed
```

## 4. Barrettes RAM (facultatif, pour vérifier la configuration totale)

```powershell
Get-CimInstance -ClassName Win32_PhysicalMemory |
    Select-Object DeviceLocator,
        @{Name='Capacity_GB'; Expression={[math]::Round($_.Capacity / 1GB, 2)}},
        Speed, Manufacturer
```

La ligne précédente donne la RAM totale ; celle-ci détaille les modules reconnus par Windows. Éviter de transmettre tout numéro de série si un autre outil l’affiche.

## 5. Carte graphique et mémoire rapportée

```powershell
Get-CimInstance -ClassName Win32_VideoController |
    Select-Object Name, DriverVersion,
        @{Name='AdapterRAM_GB_approx'; Expression={
            if ($_.AdapterRAM) {[math]::Round($_.AdapterRAM / 1GB, 2)} else {$null}
        }}
```

`AdapterRAM` est indicatif : Windows peut ne pas rapporter correctement la VRAM d’une carte récente ou intégrée. Pour la baseline R5 envisagée (DummyClassifier et régression logistique, environ 11 055 lignes × 30 variables selon la fiche UCI), une carte graphique n’est normalement pas requise.

## 6. Espace libre sur le disque système

```powershell
Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DeviceID='C:'" |
    Select-Object DeviceID, FileSystem,
        @{Name='TotalGB'; Expression={[math]::Round($_.Size / 1GB, 1)}},
        @{Name='FreeGB'; Expression={[math]::Round($_.FreeSpace / 1GB, 1)}}
```

## 7. Détecter Python sans installer quoi que ce soit

```powershell
Get-Command py, python, python3 -ErrorAction SilentlyContinue |
    Select-Object Name, CommandType, Source
```

Si le lanceur `py` est présent, exécuter :

```powershell
py -0p
py --version
py -c "import sys, platform; print('Executable:', sys.executable); print('Python:', sys.version); print('Architecture:', platform.architecture()[0]); print('Machine:', platform.machine()); print('Virtual environment:', sys.prefix != sys.base_prefix)"
py -m pip --version
py -m pip show numpy pandas scipy scikit-learn jupyter
```

`py -0p` affiche les versions Python installées et leurs chemins. Les commandes `pip show` ne font qu’afficher les paquets déjà présents ; elles ne les installent pas. Si `py` est absent mais que `Get-Command` montre un véritable `python.exe` (et non un alias de `WindowsApps`), remplacer `py` par `python` dans les commandes ci-dessus. Si aucun lanceur Python n’apparaît, ne rien installer pour l’instant : il suffit de le signaler.

## 8. Git (facultatif, utile pour la traçabilité R6 ultérieure)

```powershell
Get-Command git -ErrorAction SilentlyContinue |
    Select-Object Name, Source

if (Get-Command git -ErrorAction SilentlyContinue) { git --version }
```

Ne pas installer Git à ce stade. L’existence d’une version système ne confirme ni l’accès à un dépôt de projet ni une autorisation de pousser du code.

## 9. Si un notebook Google Colab est finalement autorisé

Ces lignes sont à exécuter dans une cellule du notebook, **pas dans PowerShell**. Elles affichent les capacités du runtime Colab sans charger le dataset :

```python
import platform, sys
print("Python:", sys.version)
print("Platform:", platform.platform())
print("Machine:", platform.machine())
```

```python
!nvidia-smi
!free -h
!df -h /content
```

Une commande `nvidia-smi` en erreur peut simplement signifier qu’aucun GPU n’est alloué. Les ressources des sessions hébergées peuvent varier d’une session à l’autre ; conserver les sorties et la date seulement si un run ultérieur est autorisé.

## 10. Ce qu’il est utile de me renvoyer

- Les sorties des sections 1–3 et 6–7 ; section 5 uniquement pour vérifier qu’un GPU n’est pas nécessaire ; section 8 si elle est disponible.
- Vous pouvez masquer le nom de compte Windows s’il apparaît dans un chemin. **Ne transmettez pas** mot de passe, clé, jeton, adresse IP/MAC, numéro de série matériel, identifiant de compte Google ni capture révélant des secrets.
- Vous pouvez aussi dire simplement si vous souhaitez privilégier le PC local ou étudier Colab. La sortie Windows ne constitue pas une autorisation d’installer, d’exécuter ou de transférer des données.

## 11. Règle de choix d’environnement

- **PC local :** choix de travail préféré pour le dataset UCI de petite taille et une baseline CPU simple, si le propriétaire autorise ce poste et si Python/dépendances adaptés sont déjà disponibles ou font l’objet d’une permission d’installation distincte.
- **Colab :** solution de repli seulement si nécessaire. C’est un environnement externe : l’accès au notebook, le transfert du fichier, le stockage temporaire, les conditions Google et l’éventuel contenu d’entreprise doivent être autorisés séparément. Ne pas téléverser le dataset ou un artefact EM par défaut.
- **Aucune action d’exécution n’est effectuée par cette fiche.** L’autorisation de R5-D exige toujours le fichier permis, la machine ou le fournisseur permis, le périmètre code/environnement et l’exécution clairement autorisés.

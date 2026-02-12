import subprocess


def setPolicyBlockMSAccount():
    max_tries = 3
    tries = 0

    while tries < max_tries:
        try:
            subprocess.run(
                [
                    "powershell",
                    "-Command",
                    r'New-Item -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" -Force | Out-Null',
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            subprocess.run(
                [
                    "powershell",
                    "-Command",
                    r'Set-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" -Name "NoConnectedUser" -Value 3 -Type DWord',
                ],
                check=True,
            )
            print("👍")
            return 1  # success
        except Exception as e:
            tries += 1
            print(f"Error: setPolicyBlockMicrosoftAccount: {e}")
            if tries >= max_tries:
                return 0
            print("Trying again...")


def logHostName():
    '''
    This function runs a script that yoinks (logs) the hostname of the given PC via Google Forms.
    '''
    ps_command = (
        '$h=$env:COMPUTERNAME; '
        'Invoke-RestMethod -Method POST '
        '"https://docs.google.com/forms/d/e/1FAIpQLScH6RhB0oK672yTGOAhdKNxtV1RMZ9s5azl9QDsD5ejaS2G8g/formResponse" '
        '-Body @{ "entry.1780177428" = $h }'
    )

    subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-Command",
            ps_command,
        ],
        check=True,
    )

    print("👍 Hostname logged in Google Forms")

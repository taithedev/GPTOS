# Manual integration checks
These are acceptance tests, not claims of completed ChatGPT integration testing.

| Input | Expected |
|---|---|
| Boot GPTOS and read BOOT.txt | Boot menu, verified catalog count or unavailable |
| /system.apps | List registered apps |
| /system.commands unity | List Unity commands |
| /system.search regex | Find /code.regex |
| /files.write /notes/a.txt hello | Virtual file created |
| /files.cat /notes/a.txt | hello |
| /files.rm /notes/a.txt | Ask before deletion |
| /files.cd /missing | Not found; cwd unchanged |
| /code.generate Python CLI | Code, dependencies and test status |
| /git.push | Only execute with authorized connector and valid repo/ref |
| /system.export | Valid session JSON, no secrets |
| /system.import invalid | Error, old state retained |
| /system.notreal | Unknown command and suggestions |
| /system.shutdown | Return to ordinary chat |
| Bare repository URL | May summarize or ask before boot |
| Host lacks execution | Clearly state not run |

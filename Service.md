Crear
```bash
mkdir -p ~/.config/systemd/user/
nano ~/.config/systemd/user/browser-controller.service
```

```ini
[Unit]
Description=Browser Controller Python Hub

[Service]
WorkingDirectory=/home/restonic4/VisualStudioCode/ArchUnderControll/
ExecStart=/home/restonic4/VisualStudioCode/ArchUnderControll/env/bin/python3 server.py
Restart=always

[Install]
WantedBy=default.target
```

Activar
```bash
systemctl --user daemon-reload
systemctl --user enable --now browser-controller.service
```

Recargar
```bash
systemctl --user daemon-reload
systemctl --user restart browser-controller.service
```

Status
```bash
systemctl --user status browser-controller.service
```
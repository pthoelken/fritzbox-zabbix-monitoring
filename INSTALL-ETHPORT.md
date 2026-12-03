# Physical Ethernet monitoring and host dashboard

1. Back up your existing environment, Compose configuration and Zabbix template.
2. Import `templates/zbx_export_templates.yaml` with Create new and Update existing enabled and Delete missing disabled. Existing template UUIDs are retained.
3. For a local build, run `docker build -t fritzbox-zabbix-monitoring:ethport .` and use that image in your existing Compose configuration.
4. Set `ENABLE_ETHPORT=true`. The REST endpoint uses HTTPS and the existing FRITZ!OS SID. `ETHPORT_VERIFY_TLS=true` is the default; prefer a trusted certificate. Disabling verification is an explicit opt-in for local testing and weakens connection security. Existing LUA TLS settings remain unchanged.
5. Optionally set `EXCLUDED_ITEM_KEYS` to a semicolon-separated list of exact disabled item keys (no wildcards).
6. Recreate the collector with `docker compose up -d --force-recreate --pull never`. Initial sender rejections may occur until discovered items are created and the Zabbix configuration cache is updated.
7. Check Ethernet items in Latest data. On the tested 7590 AX, LAN 1–4 correspond to eth0–eth3. Verify the mapping on your device.
8. Set the host macro `{$FRITZBOX.ETHPORT.MIN_SPEED:"eth1"}` to `1000` for an expected gigabit link on eth1, for example. The default of 0 disables port alarms. Adjust the five-minute missing-data threshold if using longer polling intervals.
9. Open the host dashboard for Overview, Internet & Traffic, Ethernet & Mesh, and Events & Problems. Some widgets depend on device-specific metrics.

Rollback: restore the previous image and recreate the container; disable the new discovery rule if necessary. Keep the original template backup.

Tests: `python -m unittest discover -s tests` (requires requests and fritzconnection). A local Docker build and Ethernet item discovery were successful on a 7590 AX running FRITZ!OS 8.25. Actual link downgrade detection and dashboard rendering still need verification.

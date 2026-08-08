# Troubleshooting and recovery

## Basic health checks

```bash
hermes --version
hermes status --all
hermes doctor
hermes profile list
hermes gateway status
hermes memory status
```

For an organization profile:

```bash
dolphin memory status
dolphin skills list
```

## Profile command not found

Confirm aliases:

```bash
hermes profile list
```

Recreate an alias if the profile exists:

```bash
hermes profile alias dolphin
hermes profile alias synap
hermes profile alias hygeia
```

## Wrong profile or memory

Stop the session and launch the correct alias. Do not continue company work in
the wrong profile.

Check:

```bash
hermes profile list
dolphin memory status
```

If information may have been stored in the wrong workspace, do not repeat it.
Record what happened and perform a scoped review/deletion with explicit
approval.

## Honcho unavailable

Check both routes:

```bash
curl --fail http://192.168.0.9:8000/health
curl --fail https://koolbuntu.crested-truck.ts.net/health
```

Interpretation:

- LAN works, Tailscale fails: confirm the Mac Tailscale client and tailnet
  `tcp:443` grant.
- Tailscale works, LAN fails: confirm the Mac is on the home LAN and the server
  still owns `192.168.0.9`.
- Both fail: inspect Docker services on the server.

Server check:

```bash
ssh 192.168.0.9
cd /home/adrian/Hermes-Agent/memory
docker compose ps --all
docker compose logs --tail 100 api deriver
```

Do not paste logs publicly without checking for secrets or sensitive data.

## Gateway troubleshooting

```bash
hermes gateway status
hermes gateway list
hermes logs errors
hermes logs
hermes gateway restart
```

The current default gateway runs under launchd. No messaging platform is
configured, so it primarily keeps the scheduler/runtime available.

## Clean-baseline failure

```bash
cd /Users/adrian/Desktop/hermes-setup
python3 scripts/verify_clean_baseline.py --home /Users/adrian/.hermes
```

Do not blindly delete reported files. Compare the output with the extension
policy and determine whether an update introduced bundled content or whether an
unapproved local/hub extension was added.

## Backups and recovery

Credential-bearing recovery material:

- old home: `~/.hermes-preclean-20260807`;
- full backup: `backups/hermes-preclean-20260807.zip`;
- project-manager export: `backups/project-manager-preclean-20260807.tar.gz`;
- checksums: `backups/SHA256SUMS`;
- Honcho backup on server:
  `/home/adrian/Hermes-Agent/memory/backups/20260807-215822`.

Do not import the old backup into the live clean home. Restore into a disposable
location first, validate it, and use it only to recover explicitly selected
information.

## When to stop

Stop and investigate before continuing if:

- a profile sees another company's memory;
- unauthenticated Honcho requests return `200`;
- an unexpected skill/plugin appears;
- a command prints a credential;
- the working directory or environment is uncertain;
- a write target differs from the approved target;
- tests or rollback evidence are missing.


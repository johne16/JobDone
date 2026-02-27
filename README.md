# JobDone

Send Discord webhook notifications from the command line. Built for monitoring long-running processes.

## Setup

1. Create a Discord webhook: Server Settings → Integrations → Webhooks → New Webhook
2. Copy the webhook URL
3. Set the webhook URL (either option):
   - Create a `.env` file in the project directory:
     ```
     DISCORD_WEBHOOK_URL=your_webhook_url
     ```
   - Or set it as an environment variable:
     ```
     setx DISCORD_WEBHOOK_URL "your_webhook_url"
     ```
4. Install:
   ```
   pip install -e .
   ```

## Dependencies

- `requests`

## Usage

```
jobdone [message] [-user NAME] [-embed] [embed options]
```

### Basic

```bash
jobdone                          # Sends "Job done!"
jobdone "Baseline finished"      # Custom message
jobdone -user "Experiment Bot"   # Override display name
```

### Embeds

Use `-embed` to send a rich formatted message.

```bash
jobdone -embed -title "Results" -description "Run completed successfully"
jobdone -embed -title "Run 1" -color 3066993 -footer "temp=0.3 | 100 questions"
```

### Embed fields

Use `-field Name=Value` to add inline fields. Repeatable.

```bash
jobdone -embed -title "Baseline Results" \
  -field Accuracy=72% \
  -field Duration=14min \
  -field Method="Direct QA" \
  -footer "temp=0.3"
```

### Embed + message

You can combine a plain text message with an embed.

```bash
jobdone "Run complete!" -embed -title "Results" -field Accuracy=72%
```

### All embed options

| Short | Long           | Description                  |
|-------|----------------|------------------------------|
| `-u`  | `-user`        | Override display name         |
| `-e`  | `-embed`       | Enable embed mode             |
| `-t`  | `-title`       | Embed title                   |
| `-d`  | `-description` | Embed body text               |
| `-c`  | `-color`       | Color as decimal integer      |
| `-l`  | `-url`         | Title hyperlink               |
| `-f`  | `-footer`      | Footer text                   |
| `-th` | `-thumbnail`   | Thumbnail image URL           |
| `-i`  | `-image`       | Full image URL                |
| `-a`  | `-author`      | Author name                   |
| `-F`  | `-field`       | Inline field as `Name=Value`  |

### From a Python script

```python
import subprocess
subprocess.run(["jobdone", "Pipeline finished!", "-embed", "-title", "Results",
                "-field", "Accuracy=72%", "-field", "Duration=14min"])
```

### Chained with a command

**Bash:**
```bash
python orchestrator.py && jobdone "Debate run finished"  # runs jobdone only if script succeeds
```

**Windows PowerShell:**
```powershell
python orchestrator.py; if ($LASTEXITCODE -eq 0) { jobdone "Debate run finished" }  # runs jobdone only if script succeeds
```

**PowerShell 7+:**
```powershell
python orchestrator.py && jobdone "Debate run finished"  # runs jobdone only if script succeeds
```

# Solutions

Two Power Platform solutions, kept as **unpacked source** (the classic format that `pac solution unpack` produces). Why two? See [ADR 0005](../../docs/architecture/adr/0005-two-solutions-and-source-format.md).

| Solution | Holds | Import order |
| --- | --- | --- |
| [FernhollowCore](FernhollowCore/) | Publisher `Fernhollow` (prefix `fhw`), 3 environment variables. Tables and roles are built in module 05 and join from a real export (challenge C05.1). | 1 |
| [FernhollowAgents](FernhollowAgents/) | The **Fernhollow Help** agent: instructions, conversation starters, topics (our own Conversation Start, Greeting and Escalate, plus the standard ones such as Fallback, On Error and Sign in) | 2 |

[deployment-settings.template.json](deployment-settings.template.json) sets environment variables and connection references at import time. The setup script copies it to `deployment-settings.json` (git-ignored) so you can fill in your own values.

## Layout

```text
FernhollowAgents/
  Other/Solution.xml                      solution name, version, publisher
  Other/Customizations.xml
  bots/fhw_fernhollowHelp/bot.xml         the agent record
  bots/fhw_fernhollowHelp/configuration.json   orchestration and AI settings
  botcomponents/fhw_fernhollowHelp.gpt.default/data     instructions (YAML)
  botcomponents/fhw_fernhollowHelp.topic.<Name>/data     one topic (YAML)
FernhollowCore/
  Other/Solution.xml
  Other/Customizations.xml
  environmentvariabledefinitions/fhw_<Name>/environmentvariabledefinition.xml
```

## Pack and import by hand

The setup script does all of this. By hand it looks like this:

```powershell
pac solution pack --zipfile out/FernhollowCore.zip --folder src/solutions/FernhollowCore --packagetype Unmanaged
pac solution pack --zipfile out/FernhollowAgents.zip --folder src/solutions/FernhollowAgents --packagetype Unmanaged
pac solution import --path out/FernhollowCore.zip --settings-file deployment-settings.json
pac solution import --path out/FernhollowAgents.zip --publish-changes
```

These commands make an **unmanaged** solution, for development. Test and production get a **managed** one, built once and moved by a pipeline. See [module 14](../../modules/14-alm/README.md).

Before you import, check your settings file: `python scripts/check_settings.py deployment-settings.json`.

## Export your changes back to source

After you change the agent in Copilot Studio, run these in order:

1. **Add required objects.** In Copilot Studio, open the FernhollowAgents solution and use **Add required objects**, so new topics, flows and child agents come along.
2. **Export and unpack:**

   ```powershell
   pac solution export --name FernhollowAgents --path out/FernhollowAgents.zip --overwrite
   pac solution unpack --zipfile out/FernhollowAgents.zip --folder src/solutions/FernhollowAgents --packagetype Unmanaged --allowDelete
   ```

3. **Check the diff.** Run `git diff`. You should only see your change. Put back noise such as the `<Version>` number or `synchronizationstatus` before you commit. See [CONTRIBUTING.md](../../CONTRIBUTING.md#5-export-your-work-as-readable-source).

## How this source was made (honesty note)

The first version was **written by hand**, matching the layout of real exports in Microsoft's public samples (CopilotStudioSamples and the Copilot Studio Kit, read 3 Dec 2026).

The eight standard topics (Conversational boosting, End of Conversation, Fallback, Multiple Topics Matched, On Error, Reset Conversation, Sign in, Start Over) are copied from the [account-contact-lookup sample](https://github.com/microsoft/CopilotStudioSamples/tree/main/authoring/solutions/account-contact-lookup) (Microsoft, MIT licence, read 24 Dec 2026). Only the agent name changed.

- **CI** proves it **packs**.
- **Only a real import** proves it **imports and runs**.

The status of each is in [docs/verification.md](../../docs/verification.md). After the first real import, the source is replaced by a real export, and any differences are noted there.

# GPTOS v1.0.0

A conversational operating environment by taithedev. **547 command workflows, 26 apps.**

## Boot in ChatGPT

Paste this into a new chat:

> ⟦ 𝙂𝙋𝙏𝙊𝙎 :: 𝘽𝙊𝙊𝙏 ⟧ ⌬ 0x01
>
> Boot GPTOS from https://github.com/taithedev/GPTOS and read BOOT.txt

The Unicode banner is decorative; the plain-text instruction remains the launch request.

You can try pasting the URL alone, but it may be treated as a link to summarize. If browsing is unavailable, copy or upload BOOT.txt and registry/commands.json. Confirm the launch if asked.

- [Bootloader](BOOT.txt)
- [Kernel](core/KERNEL.txt)
- [Command catalog](registry/COMMANDS.md)
- [Machine-readable registry](registry/commands.json)
- [Developer mode](apps/DEVELOPER.txt)
- [Session filesystem](core/FILESYSTEM.txt)
- [Verification](tests/TESTS.md)

Examples: `/system.home`, `/code.debug <code>`, `/files.write /notes.txt hello`, `/unity.script VR movement`, `/system.export`.

GPTOS is an opt-in chat interface and workflow specification, not a native OS, actual shell, or host-model modification. Tool access, real execution, quotas and persistence depend on the host. Commands are individually named AI workflows, not hundreds of separate executable programs. Developer mode does not bypass host safeguards. No claim of universal automatic launch or tested behavior across all models.

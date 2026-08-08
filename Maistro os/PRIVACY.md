# Privacy and Sharing

mAIstro OS is local-first, but privacy still depends on what you put into it and what you choose to share.

## Never include in a share package

- `.env` files, API keys, tokens, passwords, cookies, or private keys
- Home addresses, government identifiers, account numbers, or payment details
- Raw contact lists, attendee exports, private messages, or calendar exports
- Health, relationship, or family details that are not necessary for the recipient
- Absolute paths that expose a username or machine structure
- Live database files, browser profiles, logs, or cached sessions

## Share safely

1. Create a new export folder rather than sending your working folder.
2. Copy only the minimum files needed for the recipient's outcome.
3. Replace real names, emails, IDs, amounts, and links with clear placeholders when they are not essential.
4. Remove file metadata and operating-system artifacts such as `.DS_Store`.
5. Run `python3 scripts/privacy_scan.py <export-folder>`.
6. Open the export and review it as if you were the recipient.
7. Share credentials through a proper secret manager, never inside the package.

## Approval boundaries

An agent may prepare drafts and previews, but it must get explicit approval before sending messages, publishing, spending money, deleting material data, or making production changes unless `system/context/permissions.md` clearly grants that exact authority.

## If a leak is suspected

Stop sharing the file, revoke exposed credentials, generate replacements, inspect access logs when available, and create a new clean export. Deleting a leaked key from a folder is not enough if the folder was already sent or committed.

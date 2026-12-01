# chat-exports/ — recovered knowledge from old conversations

Landing folder for conversations exported out of a chat client, before their content is reconciled into
the workspace.

- One file per exported conversation: `YY-MM-DD_chat-export_<topic>.md`. The date is the conversation's
  own date, not the export date.
- Paste the exported block unchanged. No editing before it lands here — an edited export is a summary,
  and a summary is what you were trying to escape.
- Claude reconciles each file against the workspace and files every delta where it belongs: draft flags,
  memory, the failure archive, the citation backbone, `Progress/next-session.md`.
- After reconciliation Claude appends `[reconciled YYYY-MM-DD]` to the file's title. A file without that
  tag is unprocessed input.

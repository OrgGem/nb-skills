# File manager and storage extension

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: file, attachment, upload, download, preview, storage, S3, private URL, stream

Coverage: source-oriented overview and function locations, checked 2026-11-10 against NocoBase 2.2.40 / OrgGem commit `ef97a486a689`. Full runtime behavior is not certified; verify the active version and public exports before implementation.

## Overview

File manager connects attachment records to storage implementations and file-access behavior. Metadata access, a download URL and storage-object access are distinct operations. These functions are version-specific extension/navigation points.

## Main functions

Names below are lookup labels, not complete TypeScript signatures. Follow the source link for parameters, overloads, return types, implementation and nearby comments.

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `FileManager.registerStorageType` | Type name and storage constructor -> storage registry; inspect StorageType interface and upload/delete/stream contracts. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/@nocobase/plugin-file-manager/src/server/server.ts#L157) |
| `FileManager.registerFileAccessAuthorizer` | Named authorizer -> access-authorizer registry; inspect combination/order and supported request types before relying on it. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/@nocobase/plugin-file-manager/src/server/server.ts#L161) |
| `FileManager.getFileURL` | Attachment, preview flag and options -> resolved URL; inspect storage and access semantics, not just the returned string. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/@nocobase/plugin-file-manager/src/server/server.ts#L475) |
| `FileManager.getFileStream` | Attachment and stream options -> content stream/result, possibly delegated to a selected data source. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/@nocobase/plugin-file-manager/src/server/server.ts#L518) |

## Extension and review notes

Inspect server/index.ts public exports, server/storages and actions before writing a custom storage adapter. Preserve attachment authorization on download and preview as well as upload. Test a private file through the real HTTP route; a successful storage SDK call alone is insufficient.

## Local source

Paths are relative to the active NocoBase source root. Use local source first; the GitHub links preserve the surveyed revision.

- `packages/plugins/@nocobase/plugin-file-manager/src/server/server.ts`

## Related topics

- [Auth and permission boundaries](../core/security.md)
- [Data-source delegation](../core/data-sources.md)
- [Integration checks](../validation/test-review-fix.md)

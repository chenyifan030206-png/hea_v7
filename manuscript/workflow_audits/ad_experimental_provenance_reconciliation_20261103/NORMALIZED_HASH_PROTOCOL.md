# Byte-preserving newline reconciliation

349 localfiles versus258 pinned Git-treefiles;202 samepaths,147local-only,56remote-only.184 samepath contents are byte-identical. All18 size differences are **exactly** explained by CRLF-to-LF replacement; normalizedSHA256 equal. No samepath content conflict remains.

Raw SHA256, size and Git blobSHA1 are retained. Text normalization is an in-memory comparison only: bytes.replace(b"\r\n",b"\n"). No re-encoding, BOM removal, whitespace stripping, delimiter conversion, Unicode normalization or numeric parsing is applied. UTF8 and GB18030 recognition supports legacy CSV. AB.doc is ANSI RTF (header{\rtf), not a binary Office document; it also differs only by line endings. Binary TIFF/raw/BRML/Office containers are never newline-normalized. The initial UTF8-only pass marked two legacy files unresolved; native encoding/RTF inspection and byte-level equality subsequently closed both. No originals or existing remote blobs were rewritten.

Remote bytes were verified against their exact Git blob objectID before SHA256. A matching local raw or normalized content can supply identical Git blob bytes without a duplicate download; other blobs were fetched and hashed. LFS pointers, if encountered, are identified separately from payloads. No new original in this release exceeds50MiB, so no newLFS object/attributes are required.

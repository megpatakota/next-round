# Before every public push

1. Inspect the destination, the complete outgoing file list and every outgoing commit, including when publishing through an API.
2. Keep only the current coaching skill, README and referenced assets, working examples, offline script, tests and repository safeguards. Remove obsolete tracked files, redundant drafts and stale references. Update the public file list in tests/test_workflow.py only for a reviewed addition or removal.
3. Keep personal notes, CVs, transcripts, credentials, archives, caches and local outputs out of Git. Preserve private originals locally. Check file contents as well as names. Never publish a commit that includes private material, even if a later commit removes it.
4. Run python3 -B -m unittest discover -s tests and git diff --check. Verify the published tree after pushing. Preserve unrelated remote changes.

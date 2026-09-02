# HDF-Explorer To-Do Items

---
## Soon

### Gaps
- Windows and Linux app build scripts

### Feature Requests
- Ensure opening a file and not editing it:
	- Does not modify the "modified" date in the system metadata (ie. finder).
	- Give an option to read, copy to RAM, close file, so the file contents
	  can be viewed while the file is opened by other programs too; it just
	  isn't a live reflection of the file state.
	- Easy way to copy the filename and file path. (Right click tree?)
	- Way to close opened files via right-click.

---
## Not so soon

### Major Changes
- Rewrite in Rust and Tauri
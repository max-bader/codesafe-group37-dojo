# Secure File Management API

## Challenge Overview

In this challenge, you will take on the role of a software engineer at DataFlow Inc. tasked with fixing a critical **path traversal vulnerability** in the company's internal file management API. You'll learn how attackers can use special character sequences like `../` to access files outside their designated directories, and more importantly, how to prevent these attacks through proper input validation and path sanitization.

This challenge will teach you secure coding practices that are essential in real-world software development, particularly when building applications that handle user-provided file paths.

## Important: Code Persistence

With how the Codesafe platform is designed, particularly with how each challenge and development environment is individually provisioned to you when you start a challenge, **the code that you modify and write does NOT automatically persist** between challenges and when you restart a challenge. Challenge instances automatically are destroyed after a few hours.

If you would like to save your work on this challenge, there are two options:

- **Option #1**: Copy-paste your work into a file that you own and control (e.g., text doc on your own machine, Google Drive, GitHub). We ask that you not share your solutions publicly or with others.
- **Option #2**: Copy the `modify_me.py` file to the `/home/hacker` directory. This directory is designed to be persistent for your account.

**NOTE**: As of December 2025, the platform could be reset at any time while it is under testing and development, so you may still lose what you have in the `/home/hacker` directory. We recommend Option #1 for important work.

## Challenge Files

You will always be working in the `/challenge` folder of the environment. If your left side-bar in VSCode is set to only have the `/challenge` folder, you will see the following files/folder relevant to the challenge:

- `backup/` - This folder contains a non-writable copy of the original `modify_me.py` that you can copy over if you need to start over.
- `checker` - You will run this Python executable when you want to check your current solution to the challenge. Make sure to always run it as `./checker` in the terminal. You can read this file in VSCode to see exactly what tests are being run.
- `DESCRIPTION.md` - This is the same description you read in the original challenge's description back on the main site.
- `modify_me.py` - This is the file you will modify to complete the challenge. It contains a file management system with a path traversal vulnerability that you need to fix.

## What You Need to Do

To complete this challenge, you need to fix the security vulnerability in the file management system by implementing three incomplete functions and updating one vulnerable function in `modify_me.py`:

### 1. Implement `validate_filename()`

This function should check if a filename is safe to use. You need to add checks for:

- Path traversal sequences (like `../` or `..\`)
- Absolute paths (starting with `/` or drive letters)
- Null bytes (`\x00`)
- Other suspicious patterns

Currently, this function accepts everything, which is insecure!

### 2. Implement `sanitize_path()`

This function should take a base directory and a user-provided path, then:

- Normalize the path using `os.path.normpath()` to resolve `..` and `.` components
- Get the absolute path using `os.path.abspath()`
- Verify that the resolved path is still within the base directory
- Return the sanitized path if valid, or `None` if it tries to escape

### 3. Implement `log_security_event()`

This function should log security-related events for audit purposes. Store a dictionary in `self.security_log` containing:

- `timestamp` - When the event occurred
- `username` - Who attempted the action
- `event_type` - What type of security event (e.g., "download_attempt")
- `details` - Additional information about what happened
- `success` - Whether the attempt was successful

### 4. Fix `download_file()`

Update this function to use your `validate_filename()` and `sanitize_path()` functions before accessing files. Currently, it directly concatenates paths without any validation, which allows attackers to use `../` to access files outside their directory.

## Running the Challenge

After making your changes, open up a terminal in the VSCode workspace and run:

```bash
$ cd /challenge
$ ./checker
```

The checker will run 30+ automated tests across 5 test suites:

1. **Basic Functionality** - Ensures existing features still work
2. **Path Traversal Protection** - Verifies attacks are blocked
3. **Filename Validation** - Tests your input validation
4. **Security Logging** - Checks your audit logging
5. **Edge Cases** - Tests corner scenarios

When all tests pass, you'll receive the flag!

## Hints

If you get stuck, consider these tips:

- The `checker` script is readable - open it to see exactly what's being tested
- Python's `os.path` module has helpful functions for path manipulation
- `os.path.normpath()` resolves `.` and `..` components
- `os.path.abspath()` converts relative paths to absolute paths
- Use `os.path.commonpath()` or check if the path starts with the base directory
- Whitelisting safe characters is more secure than blacklisting dangerous ones
- Look at how the `delete_file()` function is already implemented - it has some of the security checks you need!

## What You'll Learn

By completing this challenge, you will learn:

- How path traversal attacks work (CWE-22, OWASP A01:2021)
- How to implement secure input validation for filenames
- How to use path normalization to prevent directory escape
- How to add security logging for audit purposes
- Defense-in-depth principles for file handling

These skills are directly applicable to real-world software development, especially when building web applications, APIs, cloud storage systems, or any application that handles user-provided file paths.

**NOTE**: The VSCode workspace will not automatically refresh for you when switching to a new challenge. You will need to close out of the tab with your workspace and then open a new one after starting a new challenge.

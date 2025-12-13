# Secure File Management API

## Scenario

You're a software engineer at CloudData, a company that provides cloud storage solutions. Your team maintains an internal file management API that employees use to upload, download, and manage project documents.

During a security review, the security team discovered a **path traversal vulnerability** in the file download endpoint. A malicious user could potentially access sensitive files outside their designated directory by using special path sequences like `../` in filenames.

Your manager has assigned you to fix this critical security issue. The API currently has over 500 active users, so you need to patch the vulnerability while ensuring all legitimate file operations continue to work perfectly.

## Your Task

You need to secure the file management system against path traversal attacks while maintaining all existing functionality for legitimate users.

### Requirements

1. **Fix Path Traversal Vulnerability**: Update the `download_file()` function to prevent access to files outside the user's designated directory using path traversal sequences.

2. **Implement Secure Path Validation**: Complete the `validate_filename()` function to check for malicious patterns in filenames before processing them.

3. **Add Security Logging**: Implement the `log_security_event()` function to track suspicious file access attempts for the security team.

4. **Sanitize File Paths**: Complete the `sanitize_path()` function to clean and normalize file paths safely.

5. **Maintain Existing Functionality**: Ensure legitimate file uploads, downloads, and listings still work correctly.

### What You Need to Know

- **Path Traversal Attack**: When attackers use sequences like `../` or `..\\` to access files outside their allowed directory
- **Path Normalization**: Converting paths to their canonical form to prevent bypasses
- **Input Validation**: Checking user input against allowed patterns before processing
- **Whitelist vs Blacklist**: Why allowing only safe characters is better than blocking dangerous ones

### Files

- `file_manager.py` - The file management API you need to secure
- `checker` - Run this to test your solution (you can read it to see the tests)
- `backup/file_manager.py` - Original code if you need to start over

### How to Complete This Challenge

1. Read through `file_manager.py` to understand the current implementation
2. Identify where path traversal attacks can occur
3. Implement the `validate_filename()` function to reject dangerous filenames
4. Fix the `download_file()` function to prevent directory traversal
5. Complete the `sanitize_path()` function to normalize paths safely
6. Implement `log_security_event()` for audit logging
7. Run `./checker` to verify your solution
8. When all tests pass, you'll receive the flag

### Testing Your Solution

Run the checker script:

```bash
./checker
```

The checker will verify:

- Legitimate file operations work correctly
- Path traversal attempts are blocked
- Files outside user directories cannot be accessed
- Malicious filenames are rejected
- Security events are properly logged
- Edge cases are handled safely

### Hints

- Use `os.path.normpath()` and `os.path.abspath()` to normalize paths
- Check if the resolved path starts with the allowed directory
- Consider what characters should be allowed in filenames
- Think about different path traversal techniques: `../`, `..\`, `....//`, etc.

Good luck! Remember: input validation is your first line of defense, but defense in depth means having multiple security layers.

#!/usr/bin/env python3
"""
This module provides file management services for internal projects.
Supports upload, download, list, and delete operations.

This code contains security vulnerabilities pending remediation.
Ticket #SEC-2847: Path traversal vulnerability in download_file()
"""

import os
import shutil
import hashlib
import json
from datetime import datetime
from typing import Optional, List, Dict, Tuple


class FileManager:
    """
    Manages file operations for user project directories.
    
    Each user has a designated directory where they can store files.
    This class provides methods to upload, download, list, and delete files.
    """
    
    def __init__(self, base_directory: str = "/tmp/user_files"):
        """
        Initialize the file manager.
        
        Args:
            base_directory: Root directory for all user files
        """
        self.base_directory = base_directory
        self.security_log = []
        self._setup_directories()
    
    def _setup_directories(self) -> None:
        """Create base directory structure and test files."""
        # Create base directory
        os.makedirs(self.base_directory, exist_ok=True)
        
        # Create test user directories
        test_users = ["alice", "bob", "charlie"]
        for user in test_users:
            user_dir = os.path.join(self.base_directory, user)
            os.makedirs(user_dir, exist_ok=True)
            
            # Create some test files
            test_file = os.path.join(user_dir, "project_notes.txt")
            with open(test_file, "w") as f:
                f.write(f"Project notes for {user}\n")
                f.write("This is a test file.\n")
        
        # Create a sensitive file outside user directories
        sensitive_dir = os.path.join(self.base_directory, "..", "sensitive")
        os.makedirs(sensitive_dir, exist_ok=True)
        sensitive_file = os.path.join(sensitive_dir, "secrets.txt")
        with open(sensitive_file, "w") as f:
            f.write("SENSITIVE DATA - API Keys and Credentials\n")
            f.write("This file should NOT be accessible to users!\n")
    
    def get_user_directory(self, username: str) -> str:
        """
        Get the directory path for a specific user.
        
        Args:
            username: The username
            
        Returns:
            Full path to user's directory
        """
        return os.path.join(self.base_directory, username)
    
    def upload_file(self, username: str, filename: str, content: str) -> Dict[str, any]:
        """
        Upload a file to user's directory.
        
        Args:
            username: The username
            filename: Name of the file to create
            content: Content to write to the file
            
        Returns:
            Dictionary with success status and message
        """
        try:
            # Basic validation; just check if filename is empty
            if not filename:
                return {"success": False, "message": "Filename cannot be empty"}
            
            user_dir = self.get_user_directory(username)
            
            # Create user directory if it doesn't exist
            os.makedirs(user_dir, exist_ok=True)
            
            # Build file path is vulnerable: No path validation!
            file_path = os.path.join(user_dir, filename)
            
            # Write file
            with open(file_path, "w") as f:
                f.write(content)
            
            return {
                "success": True,
                "message": f"File '{filename}' uploaded successfully",
                "path": file_path
            }
            
        except Exception as e:
            return {"success": False, "message": f"Upload failed: {str(e)}"}
    
    def download_file(self, username: str, filename: str) -> Optional[str]:
        """
        Download a file from user's directory.
        
        VULNERABLE: This function has a path traversal vulnerability!
        Attackers can use '../' to access files outside their directory.
        
        Args:
            username: The username
            filename: Name of the file to download
            
        Returns:
            File content if successful, None if file not found
        """
        try:
            user_dir = self.get_user_directory(username)
            
            # VULNERABLE: Direct path concatenation without validation!
            # An attacker could use filename="../../../etc/passwd" to access
            # files outside their directory
            file_path = os.path.join(user_dir, filename)
            
            # Check if file exists and read it
            if os.path.exists(file_path):
                with open(file_path, "r") as f:
                    return f.read()
            else:
                return None
                
        except Exception as e:
            print(f"Error downloading file: {e}")
            return None
    
    def list_files(self, username: str) -> List[Dict[str, any]]:
        """
        List all files in user's directory.
        
        Args:
            username: The username
            
        Returns:
            List of dictionaries containing file information
        """
        try:
            user_dir = self.get_user_directory(username)
            
            if not os.path.exists(user_dir):
                return []
            
            files = []
            for filename in os.listdir(user_dir):
                file_path = os.path.join(user_dir, filename)
                if os.path.isfile(file_path):
                    stat_info = os.stat(file_path)
                    files.append({
                        "name": filename,
                        "size": stat_info.st_size,
                        "modified": datetime.fromtimestamp(stat_info.st_mtime).isoformat()
                    })
            
            return files
            
        except Exception as e:
            print(f"Error listing files: {e}")
            return []
    
    def delete_file(self, username: str, filename: str) -> Dict[str, any]:
        """
        Delete a file from user's directory.
        
        Args:
            username: The username
            filename: Name of the file to delete
            
        Returns:
            Dictionary with success status and message
        """
        try:
            # Validate filename first
            if not self.validate_filename(filename):
                self.log_security_event(
                    username,
                    "delete_attempt",
                    f"Invalid filename: {filename}",
                    False
                )
                return {"success": False, "message": "Invalid filename"}
            
            user_dir = self.get_user_directory(username)
            file_path = os.path.join(user_dir, filename)
            
            # Make sure we're still in the user's directory
            real_path = os.path.realpath(file_path)
            real_user_dir = os.path.realpath(user_dir)
            
            if not real_path.startswith(real_user_dir):
                self.log_security_event(
                    username,
                    "delete_attempt",
                    f"Path traversal attempt: {filename}",
                    False
                )
                return {"success": False, "message": "Access denied"}
            
            if os.path.exists(file_path) and os.path.isfile(file_path):
                os.remove(file_path)
                return {"success": True, "message": f"File '{filename}' deleted successfully"}
            else:
                return {"success": False, "message": "File not found"}
                
        except Exception as e:
            return {"success": False, "message": f"Delete failed: {str(e)}"}
    
    def validate_filename(self, filename: str) -> bool:
        """
        Validate that a filename is safe to use.
        
        TODO: Implement proper validation to prevent path traversal attacks!
        
        This function should check for:
        - Path traversal sequences (../, ..\, etc.)
        - Absolute paths (starting with / or drive letter)
        - Null bytes
        - Other dangerous patterns
        
        Args:
            filename: The filename to validate
            
        Returns:
            True if filename is safe, False otherwise
        """
        # TODO: Implement proper validation
        # Current implementation is incomplete and insecure
        if not filename:
            return False
        
        # TODO: Add checks for path traversal patterns
        # TODO: Add checks for absolute paths
        # TODO: Add checks for null bytes
        # TODO: Add checks for other suspicious patterns
        
        return True  # Currently accepts everything but this is insecure
    
    def sanitize_path(self, base_dir: str, user_path: str) -> Optional[str]:
        """
        Sanitize and validate a file path to prevent directory traversal.
        
        TODO: Implement proper path sanitization!
        
        This function should:
        1. Normalize the path (resolve .. and . components)
        2. Get the absolute path
        3. Verify it's within the base directory
        
        Args:
            base_dir: The base directory that paths should be confined to
            user_path: The user-provided path to sanitize
            
        Returns:
            Sanitized absolute path if valid, None if invalid
        """
        # TODO: Implement proper path sanitization!
        # Use os.path.normpath() and os.path.abspath()
        # Check if the resolved path starts with base_dir
        
        pass  # Not implemented; must complete this 
    
    def log_security_event(self, username: str, event_type: str, 
                          details: str, success: bool) -> None:
        """
        Log security-related events for audit purposes.
        
        TODO: Implement security logging!
        
        This function should log:
        - Timestamp
        - Username
        - Event type (e.g., "download_attempt", "path_traversal")
        - Details about what happened
        - Whether the attempt was successful
        
        Args:
            username: The username associated with the event
            event_type: Type of security event
            details: Additional details about the event
            success: Whether the action was successful
        """
        # TODO: Implement security logging!
        # Store in self.security_log as a dictionary with all the fields
        
        pass  # Not implemented; must complete this 
    
    def get_security_log(self) -> List[Dict[str, any]]:
        """
        Retrieve the security event log.
        
        Returns:
            List of security events
        """
        return self.security_log
    
    def calculate_file_hash(self, username: str, filename: str) -> Optional[str]:
        """
        Calculate SHA-256 hash of a file for integrity verification.
        
        Args:
            username: The username
            filename: Name of the file
            
        Returns:
            Hex string of file hash, or None if file not found
        """
        try:
            user_dir = self.get_user_directory(username)
            file_path = os.path.join(user_dir, filename)
            
            if not os.path.exists(file_path):
                return None
            
            sha256_hash = hashlib.sha256()
            with open(file_path, "rb") as f:
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            
            return sha256_hash.hexdigest()
            
        except Exception as e:
            print(f"Error calculating hash: {e}")
            return None


def main():
    """
    Example usage of the FileManager class.
    This demonstrates the basic API operations.
    """
    fm = FileManager()
    
    # Upload a file
    result = fm.upload_file("alice", "test.txt", "Hello, World!")
    print(f"Upload result: {result}")
    
    # List files
    files = fm.list_files("alice")
    print(f"Files for alice: {files}")
    
    # Download a file
    content = fm.download_file("alice", "test.txt")
    print(f"Downloaded content: {content}")
    
    # Calculate file hash
    file_hash = fm.calculate_file_hash("alice", "test.txt")
    print(f"File hash: {file_hash}")


if __name__ == "__main__":
    main()
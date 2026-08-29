"""Regression test for: Console.save_text clears recorded output when file write fails."""

import pytest
import tempfile
import os

from rich.console import Console


def test_save_text_preserves_buffer_on_write_failure():
    """When save_text fails to write the file, the recorded buffer should not be cleared.
    
    Bug: save_text calls export_text(clear=True) before writing to the file.
    If the file write fails, the buffer is already cleared, losing the recorded output.
    
    Expected: The buffer should only be cleared if the file write succeeds.
    """
    console = Console(record=True)
    console.print("IMPORTANT OUTPUT")
    
    # Verify we have recorded output before the failed save
    before_text = console.export_text(clear=False)
    assert before_text == "IMPORTANT OUTPUT\n", f"Expected recorded output, got: {before_text!r}"
    
    # Try to save to a non-existent path - this should fail
    invalid_path = "/this/path/does/not/exist/output.txt"
    
    with pytest.raises(FileNotFoundError):
        console.save_text(invalid_path, clear=True)
    
    # After the failed save, the buffer should still contain the output
    # because the file write did not succeed
    after_text = console.export_text(clear=False)
    assert after_text == "IMPORTANT OUTPUT\n", (
        f"Buffer was cleared after failed save! Expected 'IMPORTANT OUTPUT\\n', got: {after_text!r}"
    )

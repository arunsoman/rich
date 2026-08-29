"""Regression test for: Console.save_text clears recorded output when file write fails."""

import pytest
import tempfile
import os

from rich.console import Console


def test_save_text_preserves_buffer_on_write_failure():
    """When save_text fails to write the file, the record buffer should not be cleared."""
    console = Console(record=True)
    console.print("IMPORTANT OUTPUT")
    
    # Verify we have recorded output before the failed save
    before_save = console.export_text(clear=False)
    assert before_save == "IMPORTANT OUTPUT\n"
    
    # Try to save to a non-existent path (should fail)
    invalid_path = "/this/path/should/not/exist/output.txt"
    
    with pytest.raises(FileNotFoundError):
        console.save_text(invalid_path, clear=True)
    
    # After the failed save, the buffer should still contain the output
    # because the file was not successfully written
    after_save = console.export_text(clear=False)
    assert after_save == "IMPORTANT OUTPUT\n", (
        "Record buffer should not be cleared when file write fails"
    )

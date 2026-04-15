# checkpoint.py

import json
import os
from config import CHECKPOINT_FILE


def load_checkpoint():
    """
    Load last saved offset.
    """
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "r") as f:
            return json.load(f)
    else:
        # Create the checkpoint file if it doesn't exist
        with open(CHECKPOINT_FILE, "w") as f:
            pass  # Write an empty dictionary to create the file
    return {"offset": 0}


def save_checkpoint(offset):
    """
    Save current progress.
    """
    with open(CHECKPOINT_FILE, "w") as f:
        json.dump({"offset": offset}, f)
import os

base_path = os.path.dirname(os.path.abspath(__file__))

CALIBRE_WEB_PATH = os.environ["CALIBRE_WEB_PATH"]
TEST_BASE = os.environ["CWT_BASE"] + os.sep
VENV_PYTHON = os.path.join("bin", "python3")
TEST_OS = "FreeBSD"
BOOT_TIME = 20
RESOURCE_DIR = os.path.join(TEST_BASE, "resources")
REPORT_DIR = os.path.join(TEST_BASE, "reports")
LOG_FILE_ENV = "CWT_LOG_FILE"
NUM_THUMBNAILS = 3
SPLIT_LIB = os.path.join(TEST_BASE, "split_lib")
SMB_LIB = os.path.join(TEST_BASE, "smb_lib")

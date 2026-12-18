import multiprocessing
import os
import sys
import types
import unittest

import helper_email_convert

# base_test imports helper_gdrive unconditionally; its Google Drive deps are not needed here
helper_gdrive = types.ModuleType("helper_gdrive")
helper_gdrive.prepare_gdrive = lambda: None
sys.modules["helper_gdrive"] = helper_gdrive

# The harness only looks under /opt
helper_email_convert.calibre_path = lambda: os.environ["CWT_CALIBRE_DIR"]
helper_email_convert.kepubify_path = lambda: os.environ["CWT_KEPUBIFY"]

from base_test import RESOURCE_POOLS, TEST_BASE

# One venv per worker; upstream hardcodes four
RESOURCE_POOLS["venv"] = [f"{TEST_BASE}venv_{n}" for n in range(1, int(os.environ["CWT_WORKERS"]) + 1)]


# main.py's scheduler without its pip installs, full discovery and poweroff
def worker(worker_id, tasks, results):
    os.environ["TEST_WORKER_ID"] = str(worker_id)
    for name in iter(tasks.get, None):
        suite = unittest.defaultTestLoader.loadTestsFromName(name)
        results.put((name, unittest.TextTestRunner(verbosity=0).run(suite).wasSuccessful()))


if __name__ == "__main__":
    multiprocessing.set_start_method("spawn")
    tasks = multiprocessing.Queue()
    results = multiprocessing.Queue()
    names = sys.argv[1:]
    workers = len(RESOURCE_POOLS["venv"])
    for name in names + [None] * workers:
        tasks.put(name)
    procs = [multiprocessing.Process(target=worker, args=(i, tasks, results)) for i in range(workers)]
    for p in procs:
        p.start()
    failed = sorted(name for name, ok in (results.get() for _ in names) if not ok)
    for p in procs:
        p.join()
    print("FAILED:", " ".join(failed) if failed else "none")
    sys.exit(bool(failed))

# Give both historical wheels a fixed ZIP timestamp.
import os

import setuptools

os.environ["SOURCE_DATE_EPOCH"] = "1787642034"
setuptools.setup()

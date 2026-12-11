import os
from datetime import datetime

import numpy as np
import pandas as pd
import psycopg2
from psycopg2.extensions import AsIs, register_adapter
from psycopg2.extras import execute_values

import config

for _tipo in (np.int64, np.int32, np.float64, np.bool_):
    register_adapter(_tipo, AsIs if _tipo is not np.bool_ else lambda v: AsIs(str(bool(v)).upper()))
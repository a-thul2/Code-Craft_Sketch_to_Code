import numpy as np
import os
import six.moves.urllib as urllib
import sys
import tarfile
import tensorflow as tf
import zipfile
import cv2

from distutils.version import StrictVersion
from collections import defaultdict
from io import StringIO
from matplotlib import pyplot as plt
from PIL import Image

# Give the path to the cloned/downloaded tensorflow's 'models' directory
sys.path.append(r"C:\HTML\pro3\models-master")
from object_detection.utils import ops as utils_ops
from object_detection.utils import label_map_util
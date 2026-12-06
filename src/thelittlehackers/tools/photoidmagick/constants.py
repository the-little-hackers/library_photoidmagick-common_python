# MIT License
#
# Copyright (C) 2026 The Little Hackers.  All rights reserved.
#
# Permission is hereby granted, free of charge, to any person obtaining
# a copy of this software and associated documentation files (the
# "Software"), to deal in the Software without restriction, including
# without limitation the rights to use, copy, modify, merge, publish,
# distribute, sublicense, and/or sell copies of the Software, and to
# permit persons to whom the Software is furnished to do so, subject to
# the following conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
# CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
# TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
# SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

from enum import StrEnum
from enum import auto


class FaceFeature(StrEnum):
    BOTTOM_LIP = auto()
    JAWLINE = auto()
    LEFT_EYE = auto()
    LEFT_EYEBROW = auto()
    NOSE_BRIDGE = auto()
    NOSE_TIP = auto()
    RIGHT_EYE = auto()
    RIGHT_EYEBROW = auto()
    TOP_LIP = auto()


class EyelidOpeningState(StrEnum):
    NORMALLY_OPEN = auto()
    NARROWED_OR_CLOSED = auto()
    WIDELY_OPEN = auto()


class BiometricPassportPhotoErrorCode(StrEnum):
    ABNORMAL_EYELID_OPENING_STATE = auto()
    MULTIPLE_FACES_DETECTED = auto()
    MISSING_FACE_FEATURES = auto()
    MOUTH_OPEN_OR_SMILING = auto()
    NO_FACE_DETECTED = auto()
    OBLIQUE_FACE_POSE = auto()
    UNEVENLY_OPEN_EYELID = auto()

    # The file is not an image that can be read (e.g., corrupted, or not
    # an image).
    UNREADABLE_PICTURE = auto()

    # A face is detected, but its features are too inconsistent to be
    # analyzed (e.g., a face too distorted, or too close to an edge).
    UNPROCESSABLE_PICTURE = auto()


# Floating-point numbers between `0.0` and `1.0` representing the
# thresholds used to determine whether an eyelid is excessively closed
# or open.  These values are used in the
# `BiometricPassportPhoto.__detect_eyelid_opening_state` function
# to assess whether the eyes meet the biometric standards for openness.
DEFAULT_MINIMUM_EYELID_OPENNESS_THRESHOLD = 0.18  # The minimum threshold below which an eyelid is considered too closed
DEFAULT_MAXIMUM_EYELID_OPENNESS_THRESHOLD = 0.9888  # The maximum threshold above which an eyelid is considered too open

# A floating-point value between `0.0` and `1.0` representing the
# maximum allowed relative difference in visible eye areas.  This
# threshold helps determine if one eye is noticeably more open or closed
# than the other.
DEFAULT_MAXIMUM_EYE_AREA_DIFFERENCE_RATIO = 0.18

# A floating-point value between `0.0` and `1.0` defining the maximum
# allowable deviation from perfect perpendicularity between the
# midsagittal facial line and the midhorizontal iris line.   A lower
# value enforces stricter alignment, ensuring the face is directly
# facing the camera.
DEFAULT_MAXIMUM_FACE_PERPENDICULARITY_DEVIATION = 0.1

# A floating-point value between `0.0` and `1.0` representing the
# maximum allowable deviation between the center of the midhorizontal
# iris line and its intersection with the midsagittal facial line.  A
# lower value enforces stricter alignment, ensuring the face is
# positioned symmetrically.
DEFAULT_MAXIMUM_FACE_ALIGNMENT_DEVIATION = 0.55

# A floating-point number between `0.0` and `1.0` representing the
# maximum acceptable relative difference between the area of the mouth
# opening (rima oris) and the combined areas of the upper and lower
# lips.  This threshold helps determine whether the mouth is excessively
# open.
DEFAULT_MAXIMUM_RIMA_ORIS_LIP_AREA_RATIO = 0.8

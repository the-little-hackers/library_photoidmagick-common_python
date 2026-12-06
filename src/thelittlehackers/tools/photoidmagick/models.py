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

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field

from thelittlehackers.tools.photoidmagick import constants


class PhotoIdRequirements(BaseModel):
    """
    The requirements that a picture must meet to make a photo ID.

    An instance created without arguments holds the default requirements.
    """
    # Instances can be shared (e.g., default requirements), therefore
    # they cannot be modified.  Unknown fields are rejected: a misspelled
    # name would otherwise silently leave the default value in place.
    model_config = ConfigDict(extra='forbid', frozen=True)

    forbid_closed_eyelid: bool = Field(
        True,
        description="Reject pictures where the subject's eyelids are closed."
    )

    forbid_excessively_open_eyelid: bool = Field(
        True,
        description="Reject pictures where the subject's eyelids are excessively open."
    )

    forbid_oblique_face: bool = Field(
        True,
        description=(
            "Reject pictures where the subject's face is turned or tilted instead "
            "of facing straight at the camera."
        )
    )

    forbid_open_mouth: bool = Field(
        True,
        description="Reject pictures where the subject's mouth is open."
    )

    forbid_unevenly_open_eyelid: bool = Field(
        True,
        description="Reject pictures where one eyelid is noticeably more open than the other."
    )

    minimum_eyelid_openness_threshold: float = Field(
        constants.DEFAULT_MINIMUM_EYELID_OPENNESS_THRESHOLD,
        description=(
            "The eyelid openness under which an eyelid is considered narrowed or "
            "closed."
        )
    )

    maximum_eyelid_openness_threshold: float = Field(
        constants.DEFAULT_MAXIMUM_EYELID_OPENNESS_THRESHOLD,
        description=(
            "The eyelid openness above which an eyelid is considered excessively "
            "open."
        )
    )

    maximum_eye_area_difference_ratio: float = Field(
        constants.DEFAULT_MAXIMUM_EYE_AREA_DIFFERENCE_RATIO,
        description=(
            "The maximum allowed relative difference in visible eye areas.  This "
            "ensures that one eye is not significantly more open or closed than "
            "the other."
        )
    )

    maximum_face_perpendicularity_deviation: float = Field(
        constants.DEFAULT_MAXIMUM_FACE_PERPENDICULARITY_DEVIATION,
        description=(
            "The maximum deviation from perfect perpendicularity between the "
            "midsagittal facial line and the midhorizontal iris line.  A lower "
            "value enforces stricter face alignment."
        )
    )

    maximum_face_alignment_deviation: float = Field(
        constants.DEFAULT_MAXIMUM_FACE_ALIGNMENT_DEVIATION,
        description=(
            "The maximum allowable deviation between the center of the "
            "midhorizontal iris line and its intersection with the midsagittal "
            "facial line.  A lower value ensures that the face is symmetrically "
            "positioned."
        )
    )

    maximum_rima_oris_lip_area_ratio: float = Field(
        constants.DEFAULT_MAXIMUM_RIMA_ORIS_LIP_AREA_RATIO,
        description=(
            "The maximum acceptable relative difference between the mouth opening "
            "area (rima oris) and the combined areas of the upper and lower lips.  "
            "This helps determine whether the mouth is excessively open."
        )
    )

# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.0] - 2026-12-06

### Changed

- **Breaking:** The root package is now `thelittlehackers`.

## [1.2.0] - 2026-12-01

### Added

- The model `PhotoIdRequirements`, in the module
  `thelittlehackers.tools.photoidmagick.models`: the requirements that a
  picture must meet to make a photo ID, with their default values.
  Its instances cannot be modified, and it rejects unknown fields.
- `pydantic` required.

## [1.1.3] - 2026-12-01

### Changed

- Revise the default photo requirements, which rejected most photos of
  faces looking at the camera:
  `DEFAULT_MINIMUM_EYELID_OPENNESS_THRESHOLD` from `0.16` to `0.18`,
  `DEFAULT_MAXIMUM_EYELID_OPENNESS_THRESHOLD` from `0.55` to `0.9888`,
  `DEFAULT_MAXIMUM_EYE_AREA_DIFFERENCE_RATIO` from `0.08` to `0.18`,
  `DEFAULT_MAXIMUM_FACE_ALIGNMENT_DEVIATION` from `0.14` to `0.55`,
  and `DEFAULT_MAXIMUM_RIMA_ORIS_LIP_AREA_RATIO` from `0.05` to `0.8`.

## [1.1.2] - 2026-12-01

### Added

- The error codes `BiometricPassportPhotoErrorCode.UNREADABLE_PICTURE`
  (the file is not an image that can be read) and
  `BiometricPassportPhotoErrorCode.UNPROCESSABLE_PICTURE` (the features
  of the detected face cannot be analyzed).

## [1.1.1] - 2025-10-04

### Changed

- Rename the feature `chin` with `jawline`

## [1.1.0] - 2025-07-24

### Added

- Initial import

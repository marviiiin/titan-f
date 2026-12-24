# TITAN-F roadside CCTV benchmark: annotations (v1)

`titan_benchmark_v1.csv` lists the 4,411 segments (17.4 h) of the unified roadside CCTV benchmark used for TITAN-F:
one row per segment with its source video, time span, label and split. **No video is included.** Obtain each source
dataset from its authors under its own terms (links on the project page), then locate every segment with
`source_file` + `segment_start_s` / `segment_end_s`.

| split | segments |
|---|---|
| train | 2,910 |
| val | 598 |
| test | 903 |

## Columns
- `segment_id`: our id for the segment
- `source`: accident, sotad, aicity, tad, accid3nd, adewopo, carla, ucsd, tudat
- `source_file`: video path relative to the dataset's own root folder. Adewopo et al. files are listed as
  `sha1:<12 hex>` of the relative path, because the original file names are YouTube titles; run
  `python adewopo_ids.py <dataset root>/raw > adewopo_map.csv` to map them. CARLA clips are our own renders and are
  not released.
- `segment_start_s`, `segment_end_s`: time span used, in seconds from the start of the video
- `label`: normal, congestion or incident
- `label_quality`: `exact` (incident time known) or `video_level` (the clip contains an incident at an unknown time;
  TAD and Accid3nD incidents)
- `split`: train / val / test, grouped by camera (`camera_group`); no group appears in two splits. TU-DAT and
  Accid3nD are test-only.
- `camera_group`: the grouping key used for the split and for the paired group bootstrap
- `collision_type` (ACCIDENT incidents) and `crash_time_s` (SO-TAD) where the source provides them

## How labels were made
- ACCIDENT: each clip is cut at the annotated crash time t_c into a pre-crash normal segment and an incident segment
  [t_c - 1, t_c + 15] s. SO-TAD crash frames are used the same way.
- AI City 2021 Track 4: anomaly intervals give incident segments, anomaly-free stretches normal ones.
- UCSD traffic: "heavy" clips are congestion, "light" clips normal, "medium" excluded as ambiguous.
- Adewopo et al.: 5,690 clips filtered to 486 segments (moving cameras, dash-cam footage and duplicates removed).
- Every video was audited for readability, frozen frames and moving or zooming cameras; segments are restricted to
  cut-free stretches. TAD clips found re-distributed inside ACCIDENT were removed before splitting.

## Licence
These annotations are released under CC BY-NC-SA 4.0 for research use. Each source dataset keeps its own licence
and terms of use (several are research-only or non-commercial); using the annotations requires obtaining the videos
from the original authors.

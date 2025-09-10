# python imports
from dataclasses import dataclass
import os
from pathlib import Path
import re

# vendor imports
from mne_bids import BIDSPath

@dataclass
class CtfRunInfo:
    participant_id: str
    date: str
    run: str

def parse_ds_name(ds_name: str) -> CtfRunInfo:
    m = re.search(r'([0-9]+)_(A|S)EF01_(20[0-9]{6})_([0-9]{3}).ds', ds_name)
    return CtfRunInfo(
        participant_id=m.group(1),
        date=m.group(3),
        run=m.group(4)
    )

def build_bids_path_from_ctf_ds_path(
    source_ds_path: os.PathLike, root: os.PathLike,
    session: str, task: str) -> BIDSPath:
    path_to_source_ds = Path(str(source_ds_path)) # convert to Path
    ctf_run_info = parse_ds_name(path_to_source_ds.name) # get .ds's name and parse
    return BIDSPath(
        subject=ctf_run_info.participant_id, session=session,
        run=ctf_run_info.run, datatype='meg', 
        task=task, root=root
    )

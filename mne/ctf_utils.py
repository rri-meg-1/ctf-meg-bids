# python imports
from dataclasses import dataclass
import os
from pathlib import Path
import re

# vendor imports
import mne
from mne_bids import BIDSPath, write_raw_bids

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
        run=ctf_run_info.run, acquisition=ctf_run_info.run, datatype='meg', 
        task=task, root=root
    )

def convert_ds_to_bids(src: str, dest: str, ses: str, task: str) -> BIDSPath:
    path_to_src_ds = Path(src)
    path_to_bids_root = Path(dest)
    bids_destination_path = build_bids_path_from_ctf_ds_path(
        path_to_src_ds,
        root=path_to_bids_root,
        session=ses, 
        task=task
    )

    raw = mne.io.read_raw_ctf(path_to_src_ds)
    return write_raw_bids(raw, bids_path=bids_destination_path)

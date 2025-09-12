# python imports
import argparse
from pathlib import Path

# vendor imports
import mne
from mne_bids import BIDSPath, write_raw_bids

# imports
from ctf_utils import convert_ds_to_bids

def _main():
    parser = argparse.ArgumentParser(
        description='Converts raw .ds recorded from a CTF MEG system to BIDS format'
    )
    # src and dest paths
    parser.add_argument('-s', '--source', 
        required=True, help='path to source .ds')
    parser.add_argument('-d', '--dest',
        required=True, help='path to BIDS root dir')

    # bids fields to fill
    parser.add_argument('-t', '--task',
        required=True, help='task name')
    parser.add_argument('-e', '--session',
        required=True, help='session name')

    args = parser.parse_args()

    path_to_new_file = convert_ds_to_bids(
        src=args.source,
        dest=args.dest,
        ses=args.session,
        task=args.task
    )
    print(path_to_new_file)

if __name__ == "__main__":
    _main()

# Using `mne-bids` to convert CTF datasets to BIDS

## Pre-requisites
You will need `miniconda` or `anaconda` or some python virtual environment manager (e.g. `virtualenv`). 

Install at least `mne`, `mne-bids` and `ipyfilechooser`, along with their dependencies. 

If you use `conda`, you may create an environment from `environment.yml` in this directory. 

## Steps to take
### conversion using a `jupyter` notebook 
Check [this jupyter notebook](./ctf_ds_bids.ipynb). 
You will be able to convert CTF `.ds` datasets manually, one at a time.

### conversion on the command line
Invoke [this script](./convert_ctf_ds_to_bids.py). 

Not sure how to use the script? 
try:
```bash
python3 YOUR_PATH_TO/convert_ctf_ds_to_bids.py -h
```

TBC

References
----------
Appelhoff, S., Sanderson, M., Brooks, T., Vliet, M., Quentin, R., Holdgraf, C., Chaumon, M., Mikulan, E., Tavabi, K., Höchenberger, R., Welke, D., Brunner, C., Rockhill, A., Larson, E., Gramfort, A. and Jas, M. (2019). MNE-BIDS: Organizing electrophysiological data into the BIDS format and facilitating their analysis. Journal of Open Source Software 4: (1896).https://doi.org/10.21105/joss.01896

Niso, G., Gorgolewski, K. J., Bock, E., Brooks, T. L., Flandin, G., Gramfort, A., Henson, R. N., Jas, M., Litvak, V., Moreau, J., Oostenveld, R., Schoffelen, J., Tadel, F., Wexler, J., Baillet, S. (2018). MEG-BIDS, the brain imaging data structure extended to magnetoencephalography. Scientific Data, 5, 180110.https://doi.org/10.1038/sdata.2018.110


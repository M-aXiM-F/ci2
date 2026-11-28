#ala5.pov
##what ala5.pov does
ala5.pov takes an "ala.pov" file, and uses POVRAY to render 5 alanine molecules in a pentagon shape

##how to use ala5.pov:
```bash
git clone git@github.com:M-aXim-F/ci2.git
cd ci2/A07/
python3 -m venv .venv
. .venv/bin/activate
pip install openbabel
obabel ala.smi -O ala.pov --gen3D
sudo apt install povray
povray +Iala5.pov +Oala5.png +W100 +H800 +A -D
```

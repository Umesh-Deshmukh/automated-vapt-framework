@echo off
 cd /d E:\automated-vapt-framework
python -m vapt_framework scan --config config.localhost.json
pause 
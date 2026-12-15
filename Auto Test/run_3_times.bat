@echo off
for %%i in (1 2 3) do (
  echo ===== LAN %%i =====
  py -m pytest --headless --html=reports\report_run%%i.html --self-contained-html || exit /b 1
)
echo DAT 3/3 LAN LIEN TIEP

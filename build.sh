find core -type d -name "__pycache__" -exec rm -rf {} +
rm -rf core/Fast.egg-info/
rm -rf release/
rm -f release.zip
(cd core && zip -r ../release.zip .)
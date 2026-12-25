set -e
python choose.py stage
python delivery.py
node collect.cjs candidate >build/logs/recovered 2>&1
NODE_PATH="$MW/node_modules:$NODE_PATH" node transitions.cjs candidate >>build/logs/recovered 2>&1
python quality.py candidate
python current_and_new.py assembled current-ground proposed-ground proposed-field >build/logs/joins 2>&1

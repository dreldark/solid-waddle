#!/bin/bash
# Deploy script - run from ~/yourapp
set -e
echo "Deploying to 153.92.223.34..."
scp -i ~/.ssh/agent_key app.py root@153.92.223.34:/opt/yourapp/app.py
scp -i ~/.ssh/agent_key requirements.txt root@153.92.223.34:/opt/yourapp/requirements.txt
ssh -i ~/.ssh/agent_key root@153.92.223.34 "cd /opt/yourapp && . venv/bin/activate && pip install -r requirements.txt -q && systemctl restart yourapp && systemctl is-active yourapp"
echo "Done. Service restarted."
#!/usr/bin/env python3

from flask import jsonify, request
from models import Ddudus, db

@app.route('/api/ddudus/daily/list', methods=['GET'])
def get_ddudus_daily_list():
    # ... existing code to retrieve daily list ... 
    ddudus_data = []
    for ddudu in daily_list:
        ddudu_data = {
            'id': ddudu.id,
            'name': ddudu.name,
            'postponedAt': ddudu.postponed_at,  # Add postponedAt field
            # ... other fields ... 
        }
        ddudus_data.append(ddudu_data)
    return jsonify(ddudus_data)

# ... other API definitions ...
#!/usr/bin/env python3

from flask import jsonify, request
from models import Ddudus, db

@app.route('/api/ddudus/<int:id>', methods=['GET'])
def get_ddudus_detail(id):
    ddudu = Ddudus.query.get(id)
    if not ddudu:
        return jsonify({'error': 'Ddudus not found'}), 404
    ddudu_data = {
        'id': ddudu.id,
        'name': ddudu.name,
        'postponedAt': ddudu.postponed_at,  # Add postponedAt field
        # ... other fields ... 
    }
    return jsonify(ddudu_data)

# ... other API definitions ...
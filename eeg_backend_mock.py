# Quick Technical Interview: Simple EEG Mock Data API (10 minutes)

"""
Problem Statement:
================

Create a simple REST API that generates mock EEG data for one electrode.
Focus on core functionality only - this should be completable in 10 minutes.

Simplified Requirements:
=======================

1. Single API Endpoint:
   - GET /eeg/data/1second - Return 1 second of EEG data (250 samples)
   - Each sample should be spaced 4ms apart (1000ms / 250 samples = 4ms)
   - Example: GET /eeg/data/1second returns 250 samples with proper timing

2. Data Generation:
   - Generate 250 samples per second (250 Hz sampling rate)
   - Each sample represents voltage in microvolts (-50 to +50 μV)
   - Add precise timestamps (4ms intervals between samples)
   - Use basic sine wave + random noise

3. Data Format (JSON):
   {
     "samples": [
       {
         "timestamp": "2024-01-15T10:30:45.123Z",
         "voltage_uv": -23.45
       }
     ]
   }

4. Technical Requirements:
   - Use Flask (simpler than FastAPI for quick implementation)
   - No real-time streaming needed
   - No configuration endpoints
   - Basic error handling only

Implementation Tasks (10 minutes):
=================================

TODO 1: Setup Flask App (2 minutes)
- Import Flask and required libraries
- Create basic Flask application
- Add single route for /eeg/data/1second

TODO 2: Signal Generation Function (3 minutes)
- Create function to generate 250 EEG samples (1 second worth)
- Use math.sin() for base signal (10 Hz frequency)
- Add random.uniform() for noise (-5 to +5 μV)
- Calculate proper timestamps with 4ms intervals

TODO 3: API Endpoint (3 minutes)
- Implement GET /eeg/data/1second endpoint
- Generate exactly 250 samples with proper timing
- Add timestamps spaced 4ms apart
- Return JSON response with all 250 samples

TODO 4: Basic Testing (2 minutes)
- Run the application
- Test with browser: http://localhost:5000/eeg/data/1second
- Verify 250 samples with correct timing intervals

Evaluation Criteria:
===================

1. Working API (60%)
   - Flask app runs without errors
   - Endpoint returns valid JSON
   - Correct number of samples generated

2. Realistic Data (25%)
   - Voltage values in reasonable range
   - Timestamps are properly formatted
   - Some variation in the signal

3. Code Quality (15%)
   - Clean, readable code
   - Basic error handling
   - Proper JSON formatting

Hints:
======
- Use math.sin() for base wave generation
- Use random.uniform() for simple noise
- Use datetime.now().isoformat() for timestamps
- Flask jsonify() for easy JSON responses
"""

# Starter code template (copy and implement):

from flask import Flask, jsonify
import math
import random
from datetime import datetime, timedelta
import time

app = Flask(__name__)

def generate_eeg_samples():
    """Generate 250 EEG samples for 1 second of data."""
    # TODO: Generate 250 samples with 4ms intervals
    # Hint: samples = []
    # Hint: base_time = datetime.now()
    # Hint: for i in range(250):
    # Hint:     timestamp = base_time + timedelta(milliseconds=i * 4)
    # Hint:     time_in_seconds = i / 250.0  # For sine wave calculation
    # Hint:     base_signal = math.sin(time_in_seconds * 2 * math.pi * 10)  # 10 Hz
    # Hint:     noise = random.uniform(-5, 5)
    # Hint:     voltage = (base_signal * 20) + noise  # Scale to ±20μV + noise
    # Hint:     samples.append({"timestamp": timestamp.isoformat(), "voltage_uv": voltage})
    pass

@app.route('/eeg/data/1second')
def get_eeg_data():
    """Return 1 second of EEG data (250 samples)."""
    # TODO: Generate 250 samples and return JSON
    # Hint: samples = generate_eeg_samples()
    # Hint: return jsonify({"samples": samples})
    pass

if __name__ == '__main__':
    app.run(debug=True, port=5000)

# Expected output example:
# GET /eeg/data/1second should return:
# {
#   "samples": [
#     {"timestamp": "2024-01-15T10:30:45.000000", "voltage_uv": -12.34},
#     {"timestamp": "2024-01-15T10:30:45.004000", "voltage_uv": 8.76},
#     {"timestamp": "2024-01-15T10:30:45.008000", "voltage_uv": -3.21},
#     ... (247 more samples, each 4ms apart)
#     {"timestamp": "2024-01-15T10:30:45.996000", "voltage_uv": 15.67}
#   ]
# }
# Total: 250 samples spanning exactly 1 second (0ms to 996ms)
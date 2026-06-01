import sys, os
# Ensure project root is in PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import json
import argparse
from app.processor import process_data

def main():
    parser = argparse.ArgumentParser(description='Process JSON via CLI')
    parser.add_argument('input', help='Path to input JSON file')
    parser.add_argument('-o', '--output', help='Path for output JSON', default='output.json')
    args = parser.parse_args()

    with open(args.input, 'r') as f:
        data = json.load(f)
    result = process_data(data)
    with open(args.output, 'w') as f:
        json.dump(result, f, indent=2)
    print(f'Processed data written to {args.output}')

if __name__ == '__main__':
    main()

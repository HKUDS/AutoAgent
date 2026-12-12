import argparse
import json


def format_rate(success, total):
    percent = f'{success / total * 100:.4f}%' if total else 'N/A'
    return f'{success}/{total} = {percent}'


def main():
    parser = argparse.ArgumentParser(description="Get agent's gaia score")
    parser.add_argument('--file', default='/Users/tangjiabin/Documents/reasoning/metachain/evaluation_results/gaia/system_triage_agent/claude-3-5-sonnet-20241022_maxiter/output.jsonl', type=str, help="Path to the agent's output.jsonl")
    args = parser.parse_args()
    this_log = args.file
    outs = []
    with open(this_log, 'r') as f:
        lines = f.readlines()
        for line in lines:
            outs.append(json.loads(line))
    print(f'Reading {this_log}')
    if not outs:
        parser.error(f'no results to score in {this_log}')
    print(f'Metadata:\n {outs[0]["metadata"]}')

    total = 0
    success = 0
    l1_total = 0
    l1_success = 0
    l2_total = 0
    l2_success = 0  
    l3_total = 0
    l3_success = 0
    for out in outs:
        total += 1
        if out['test_result']['score']:
            success += 1
        if out['instance']['Level'] == "1":
            l1_total += 1
            if out['test_result']['score']:
                l1_success += 1
        elif out['instance']['Level'] == "2":
            l2_total += 1
            if out['test_result']['score']:
                l2_success += 1
        elif out['instance']['Level'] == "3":
            l3_total += 1
            if out['test_result']['score']:
                l3_success += 1
    print(f'Success rate: {format_rate(success, total)}')
    print(f'L1 success rate: {format_rate(l1_success, l1_total)}')
    print(f'L2 success rate: {format_rate(l2_success, l2_total)}')
    print(f'L3 success rate: {format_rate(l3_success, l3_total)}')


if __name__ == '__main__':
    main()

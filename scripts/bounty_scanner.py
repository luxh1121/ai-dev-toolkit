#!/usr/bin/env python3
"""GitHub Bounty Scanner - Find open bounty issues on GitHub."""

import argparse
import json
import os
import sys
import urllib.request
import urllib.parse


def search_bounties(min_stars=100, min_bounty=20, language=None, limit=20):
    """Search GitHub for open bounty issues."""
    query_parts = ['label:"💎 Bounty"', 'state:open']
    if language:
        query_parts.append(f'language:{language}')
    
    query = ' '.join(query_parts)
    params = urllib.parse.urlencode({
        'q': query,
        'sort': 'created',
        'order': 'desc',
        'per_page': limit
    })
    
    url = f'https://api.github.com/search/issues?{params}'
    token = os.environ.get('GITHUB_TOKEN', '')
    
    req = urllib.request.Request(url)
    req.add_header('Accept', 'application/vnd.github.v3+json')
    if token:
        req.add_header('Authorization', f'Bearer {token}')
    
    proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('HTTP_PROXY')
    if proxy:
        handler = urllib.request.ProxyHandler({'https': proxy, 'http': proxy})
        opener = urllib.request.build_opener(handler)
    else:
        opener = urllib.request.build_opener()
    
    with opener.open(req, timeout=30) as resp:
        data = json.loads(resp.read())
    
    results = []
    for item in data.get('items', []):
        labels = [l['name'] for l in item.get('labels', [])]
        bounty_labels = [l for l in labels if '$' in l]
        
        # Parse bounty amount
        amount = 0
        for bl in bounty_labels:
            try:
                amount = max(amount, int(bl.replace('$', '').replace(',', '').replace('k', '000')))
            except ValueError:
                pass
        
        if amount < min_bounty:
            continue
        
        repo_url = item.get('repository_url', '')
        repo = '/'.join(repo_url.split('/')[-2:])
        
        results.append({
            'repo': repo,
            'number': item['number'],
            'title': item['title'],
            'amount': amount,
            'comments': item.get('comments', 0),
            'url': item.get('html_url', ''),
            'labels': labels
        })
    
    return results


def main():
    parser = argparse.ArgumentParser(description='GitHub Bounty Scanner')
    parser.add_argument('--min-stars', type=int, default=100)
    parser.add_argument('--min-bounty', type=int, default=20)
    parser.add_argument('--language', type=str, default=None)
    parser.add_argument('--limit', type=int, default=20)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    
    results = search_bounties(args.min_stars, args.min_bounty, args.language, args.limit)
    
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f'Found {len(results)} bounties (>=${args.min_bounty})')
        print()
        for r in results:
            print(f"[{r['repo']}] #{r['number']} {r['title']}")
            print(f"  💰${r['amount']} | 💬{r['comments']} comments")
            print(f"  {r['url']}")
            print()


if __name__ == '__main__':
    main()

"""temps.json (début de chaque phrase, fin) à partir de la voix : python temps.py"""
import json, os
I = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(I + '/kola.json')); m = json.load(open(I + '/voix/kola.mots.json')); p = []; i = 0
for q in d['plans']: p.append(m[i]['debut']); i += len(q['texte'].split())
assert i == len(m); json.dump({'p': [round(max(x - .03, 0), 2) for x in p], 'fin': round(m[-1]['fin'] + d['plans'][-1]['pause_apres'] + .1, 1)}, open(I + '/temps.json', 'w')); print(open(I + '/temps.json').read())

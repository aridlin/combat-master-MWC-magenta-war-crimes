"""Cross-check catalogue coverage and safety rules for the Season 6 preset."""
import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from sight_customization import KEEP, mapped_texture
from skybox.bundles import TARGETS

CONFIG = Path(__file__).resolve().parents[1] / 'config'


def read(name):
    return json.loads((CONFIG / (name + '.json')).read_text())


class SeasonSix(unittest.TestCase):
    def test_operator_identity_across_views(self):
        world = read('operator-targets')
        arms = read('operator-first-person-targets')
        for index in (world, arms):
            self.assertEqual(index['build_id'], read('preset')['expected_build_id'])
            self.assertEqual([r['id'] for r in index['operators']], [f'operator_{i}' for i in range(34)])
        for body, view in zip(world['operators'], arms['operators']):
            for field in ('id', 'internal_name', 'resource_path_id', 'name'):
                self.assertEqual(body[field], view[field])
            self.assertTrue(view['renderers'])
        self.assertEqual([r['internal_name'] for r in world['operators'][-2:]], ['32.AngelRacer','33.AngelDevil'])

    def test_only_reviewed_diffuse_arrays(self):
        arrays = read('array-layers')['arrays']
        self.assertEqual(len({a['id'] for a in arrays}), 5)
        self.assertEqual(sum(len(a['categories']) for a in arrays), 58)
        for a in arrays:
            self.assertRegex(a['source_sha256'], r'^[0-9a-f]{64}$')
            self.assertTrue(set(a['categories']) <= read('preset')['categories'].keys())
        pokrovsk = 'src/maps/brmap_pokrovsk_s'
        self.assertEqual([a['name'] for a in arrays if a['bundle']==pokrovsk], ['MicroSplatConfig_diff_tarray'])
        self.assertEqual(len(TARGETS[pokrovsk]), 3)

    def test_sight_choices_and_stale_id_refusal(self):
        rows = read('sight-map')
        self.assertEqual(len({r['id'] for r in rows}), 51)
        self.assertEqual(sum(r['label'] not in KEEP for r in rows), 41)
        self.assertEqual({r['id'] for r in rows if r['texture']['name'].endswith('_S6_Racing')}, {274,526,784})
        sample = rows[-1]
        obj = SimpleNamespace(type=SimpleNamespace(name='Texture2D'), path_id=sample['texture']['id'],
                              peek_name=lambda: sample['texture']['name'])
        env = SimpleNamespace(objects=[obj])
        self.assertIs(mapped_texture(env,sample),obj)
        obj.path_id += 1
        with self.assertRaises(ValueError):
            mapped_texture(env,sample)

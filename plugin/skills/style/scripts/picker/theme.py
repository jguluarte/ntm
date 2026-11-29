import random
from dataclasses import dataclass
from pathlib import Path

import jsonschema
import yaml

OPTIONS_SCHEMA = Path(__file__).with_name("options.schema.yaml")

SPEAKER_RATE = "speaker_rate"
DEFAULT_SPEAKER_RATE = 0.5
POOLS_BY_KIND = "pools"
FILE = "file"
ROLES = "roles"
ENTRIES_BY_SLUG = "entries"
WEIGHT = "weight"
DEFAULT_WEIGHT = 1
SCORE = "score"
DEFAULT_SCORE = 0
PERSPECTIVE_ROLE = "perspective"
REFERENCE_ROLE = "reference"
SPEAKER_ROLE = "speaker"

ABOUT = "about"
LINES = "lines"
RIFFS = "riffs"

SEQUENCE_TAG = "tag:yaml.org,2002:seq"
NULL_TAG = "tag:yaml.org,2002:null"


class InvalidTheme(ValueError):
    def __init__(self, where, why):
        super().__init__(f"{where}: {why}")


class MissingWeight(ValueError):
    def __init__(self):
        super().__init__("every option weighs 0")


class MissingReference(ValueError):
    def __init__(self, kind):
        super().__init__(f"no reference outside {kind}")


class UnknownEntryFile(ValueError):
    def __init__(self, file_name):
        super().__init__(f"no pool uses {file_name}")


@dataclass(frozen=True)
class Option:
    kind: str
    slug: str
    weight: float
    score: float

    @classmethod
    def from_entry(cls, kind, slug, entry):
        fields = entry or {}
        weight = fields.get(WEIGHT, DEFAULT_WEIGHT)
        score = fields.get(SCORE, DEFAULT_SCORE)
        return cls(kind, slug, weight, score)

    @property
    def name(self):
        return f"{self.kind}/{self.slug}"

    @property
    def draw_weight(self):
        return self.weight * 2 ** self.score


class Lottery:
    def __init__(self, draw_weights, seed=None):
        self._generator = random.Random(seed)
        total = sum(draw_weights.values())
        self.chance_by_candidate = {
            candidate: draw_weight / total
            for candidate, draw_weight in draw_weights.items()
        }

    def draw(self):
        candidates = list(self.chance_by_candidate)
        chances = self.chance_by_candidate.values()
        [winner] = self._generator.choices(candidates, weights=chances)
        return winner


class _OptionsDumper(yaml.SafeDumper):
    def represent_list_on_one_line(self, items):
        return self.represent_sequence(SEQUENCE_TAG, items, flow_style=True)

    def represent_bare_entry(self, _):
        return self.represent_scalar(NULL_TAG, "")


_OptionsDumper.add_representer(list, _OptionsDumper.represent_list_on_one_line)
_OptionsDumper.add_representer(type(None), _OptionsDumper.represent_bare_entry)


class Theme:
    def __init__(self, path, seed=None):
        self.path = path
        self._seeds = random.Random(seed)
        self._fields = self._load(path)
        self._validate(self._fields)
        self._speaker_rate = self._fields.pop(
            SPEAKER_RATE, DEFAULT_SPEAKER_RATE,
        )
        self._speakers = self._read_options(SPEAKER_ROLE)
        self._other_perspectives = self._read_options(PERSPECTIVE_ROLE)
        self._references = self._read_options(REFERENCE_ROLE)

    @property
    def perspectives(self):
        return self._speakers + self._other_perspectives

    @property
    def references(self):
        return list(self._references)

    def perspective_lottery(self, resting=frozenset()):
        speakers = self._awake(self._speakers, resting)
        others = self._awake(self._other_perspectives, resting)

        if not self._any_weight(speakers + others):
            speakers, others = self._speakers, self._other_perspectives

        speaker_rate = self.speaker_rate
        draw_weights = {
            **self._scaled_to(speaker_rate, speakers),
            **self._scaled_to(1 - speaker_rate, others),
        }
        return self._lottery_of(draw_weights)

    def reference_lottery_outside(self, kind, resting=frozenset()):
        references = [
            option for option in self._references if option.kind != kind
        ]

        if not references:
            raise MissingReference(kind)

        awake = self._awake(references, resting)
        candidates = awake if self._any_weight(awake) else references
        draw_weights = {option: option.draw_weight for option in candidates}
        return self._lottery_of(draw_weights)

    def draw_perspective(self, resting=frozenset()):
        return self.perspective_lottery(resting).draw()

    def draw_reference_outside(self, kind, resting=frozenset()):
        return self.reference_lottery_outside(kind, resting).draw()

    def entries_from(self, file_name):
        names = []

        for kind, pool in self._fields[POOLS_BY_KIND].items():
            if pool.get(FILE) == file_name:
                names += [f"{kind}/{slug}" for slug in pool[ENTRIES_BY_SLUG]]

        if not names:
            raise UnknownEntryFile(file_name)

        return names

    def entries_with_role(self, role):
        names = []

        for kind, pool in self._fields[POOLS_BY_KIND].items():
            if role in pool[ROLES]:
                names += [f"{kind}/{slug}" for slug in pool[ENTRIES_BY_SLUG]]

        return names

    def has_entry(self, entry_name):
        kind, _, slug = entry_name.partition("/")
        pools = self._fields[POOLS_BY_KIND]
        return kind in pools and slug in pools[kind][ENTRIES_BY_SLUG]

    def weight_of(self, entry_name):
        kind, slug = entry_name.split("/")
        entries_by_slug = self._fields[POOLS_BY_KIND][kind][ENTRIES_BY_SLUG]
        entry = entries_by_slug[slug] or {}
        return entry.get(WEIGHT, DEFAULT_WEIGHT)

    def set_weight(self, entry_name, weight):
        kind, slug = entry_name.split("/")
        entries_by_slug = self._fields[POOLS_BY_KIND][kind][ENTRIES_BY_SLUG]
        entry = entries_by_slug[slug] or {}
        entries_by_slug[slug] = {**entry, WEIGHT: weight}

    def score_of(self, entry_name):
        kind, slug = entry_name.split("/")
        entries_by_slug = self._fields[POOLS_BY_KIND][kind][ENTRIES_BY_SLUG]
        entry = entries_by_slug[slug] or {}
        return entry.get(SCORE, DEFAULT_SCORE)

    def set_score(self, entry_name, score):
        kind, slug = entry_name.split("/")
        entries_by_slug = self._fields[POOLS_BY_KIND][kind][ENTRIES_BY_SLUG]
        entry = entries_by_slug[slug] or {}
        entries_by_slug[slug] = {**entry, SCORE: score}

    @property
    def speaker_rate(self):
        return self._speaker_rate

    def set_speaker_rate(self, speaker_rate):
        self._speaker_rate = speaker_rate

    def save(self, path):
        in_schema_order = {SPEAKER_RATE: self._speaker_rate, **self._fields}
        text = yaml.dump(
            in_schema_order, Dumper=_OptionsDumper, sort_keys=False,
        )
        Path(path).write_text(text, encoding="utf-8")

    def _read_options(self, role):
        options = []

        for kind, pool in self._fields[POOLS_BY_KIND].items():
            if role in pool[ROLES]:
                for slug, entry in pool[ENTRIES_BY_SLUG].items():
                    option = Option.from_entry(kind, slug, entry)
                    options.append(option)

        return options

    def _lottery_of(self, draw_weights):
        if not any(draw_weights.values()):
            raise MissingWeight()

        return Lottery(draw_weights, self._seeds.random())

    @staticmethod
    def _awake(options, resting):
        return [option for option in options if option.name not in resting]

    @staticmethod
    def _any_weight(options):
        return any(option.draw_weight for option in options)

    @staticmethod
    def _scaled_to(share, options):
        total = sum(option.draw_weight for option in options)
        scale = share / total if total else 0
        return {option: option.draw_weight * scale for option in options}

    @staticmethod
    def _load(path):
        with open(path, encoding="utf-8") as file:
            return yaml.safe_load(file)

    @classmethod
    def _validate(cls, fields):
        try:
            jsonschema.validate(fields, cls._load(OPTIONS_SCHEMA))
        except jsonschema.ValidationError as error:
            raise InvalidTheme(error.json_path, error.message) from None


class EntryFile:
    def __init__(self, path):
        with open(path, encoding="utf-8") as file:
            fields = yaml.safe_load(file)

        self.name = Path(path).name
        self.line_counts = self._count_lines(fields)

    @classmethod
    def _count_lines(cls, fields):
        line_counts = {}

        for kind, entries_by_slug in cls._without_about(fields):
            for slug, entry in cls._without_about(entries_by_slug):
                lines = entry.get(LINES, []) + entry.get(RIFFS, [])
                line_counts[f"{kind}/{slug}"] = len(lines)

        return line_counts

    @staticmethod
    def _without_about(fields):
        return [(key, value) for key, value in fields.items() if key != ABOUT]

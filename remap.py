"""Translate inherited Anima block indices without modifying cached tensors."""

import re

# Output positions occupied by new blocks at each expansion.
NEW = {40: {2, 5, 8, 11, 14, 17, 21, 24, 27, 30, 33, 36}, 52: set(range(3, 48, 4))}
KEY = re.compile(r"^(?:lora_unet_blocks_(\d+)_|diffusion_model\.blocks\.(\d+)\.)")
PAIRS = ((".lora_down.weight", ".lora_up.weight"), (".lora_A.weight", ".lora_B.weight"))


def destinations(source, target):
    if (source, target) not in ((28, 40), (28, 52), (40, 52)):
        return None
    ids = list(range(source))
    for size, inserted in NEW.items():
        if source < size <= target:
            inherited = [i for i in range(size) if i not in inserted]
            ids = [inherited[i] for i in ids]
    return ids


def translate(weights, target):
    if target not in NEW:
        return weights, None
    matches = {}
    seen = set()
    formats = set()
    for key in weights:
        match = KEY.match(key)
        if not match:
            continue
        group = match.lastindex
        formats.add(group)
        index = int(match[group])
        matches[key] = (index, *match.span(group))
        for down, up in PAIRS:
            if key.endswith(down) and key[: -len(down)] + up in weights:
                seen.add(index)
    mapping = destinations(len(seen), target)
    if (
        mapping is None
        or len(formats) != 1
        or seen != set(range(len(seen)))
        or any(i not in seen for i, _, _ in matches.values())
    ):
        return weights, None
    result = {}
    for key, tensor in weights.items():
        if key in matches:
            index, start, end = matches[key]
            key = key[:start] + str(mapping[index]) + key[end:]
        if key in result:
            return weights, None
        result[key] = tensor
    return result, mapping

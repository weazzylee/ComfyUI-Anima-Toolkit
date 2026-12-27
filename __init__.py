"""ComfyUI startup extension. AutoLoRA."""

import functools
import logging

import comfy.sd
import comfy.model_base
from .remap import translate

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

LOG = logging.getLogger("AnimaAutoLoRA")


def install():
    original = comfy.sd.load_lora_for_models
    if getattr(original, "_anima_auto_lora", False):
        return

    @functools.wraps(original)
    def load(model, clip, lora, *args, **kwargs):
        base = getattr(model, "model", None)
        if isinstance(base, getattr(comfy.model_base, "Anima", ())):
            blocks = getattr(base.diffusion_model, "blocks", ())
            lora, route = translate(lora, len(blocks))
            if route:
                LOG.info(
                    "[AnimaAutoLoRA] %d -> %d blocks, destinations %s",
                    len(route),
                    len(blocks),
                    route,
                )
        return original(model, clip, lora, *args, **kwargs)

    load._anima_auto_lora = True
    comfy.sd.load_lora_for_models = load
    LOG.info("[AnimaAutoLoRA] enabled")


install()

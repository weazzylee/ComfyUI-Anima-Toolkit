# Anima AutoLoRA — LoRA Compatibility for 2.9B & 3.8B

AutoLoRA lets you use a LoRA trained on Anima Base 1.0 with Anima 2.9B and 3.8B, or a 2.9B LoRA with 3.8B. No retraining is required. AutoLoRA remaps weights in memory and leaves your LoRA files untouched.

[Русский](README.ru.md) · [Comfy Registry](https://registry.comfy.org/nodes/anima-autolora) · [Install](#install) · [Report a problem](https://github.com/weazzylee/ComfyUI-Anima-Toolkit/issues)

## What changes with AutoLoRA?

Both images in each pair use the same character LoRA. The left column uses the standard ComfyUI loader. On the right, AutoLoRA remaps the weights. Look at the ear jewelry and crossed straps in the 2.9B portrait.

### Anima 2.9B · Portrait · LoRA 1.0

| AutoLoRA off | AutoLoRA on |
| :---: | :---: |
| [![Anima 2.9B · Portrait · AutoLoRA off](docs/comparisons/Portrait-29-OFF.png)](docs/comparisons/Portrait-29-OFF.png) | [![Anima 2.9B · Portrait · AutoLoRA on](docs/comparisons/Portrait-29-ON.png)](docs/comparisons/Portrait-29-ON.png) |

### Anima 3.8B · Thief · LoRA 0.5

| AutoLoRA off | AutoLoRA on |
| :---: | :---: |
| [![Anima 3.8B · Thief · AutoLoRA off](docs/comparisons/Thief-38-OFF.png)](docs/comparisons/Thief-38-OFF.png) | [![Anima 3.8B · Thief · AutoLoRA on](docs/comparisons/Thief-38-ON.png)](docs/comparisons/Thief-38-ON.png) |

Each pair uses identical prompts, LoRA strength and sampling settings. All images were generated at **832 × 1216** with seed **123456**.

<details>
<summary>Four more pairs, including the Base 1.0 controls</summary>

### Anima 2.9B · Thief · LoRA 0.5

| AutoLoRA off | AutoLoRA on |
| :---: | :---: |
| [![Anima 2.9B · Thief · AutoLoRA off](docs/comparisons/Thief-29-OFF.png)](docs/comparisons/Thief-29-OFF.png) | [![Anima 2.9B · Thief · AutoLoRA on](docs/comparisons/Thief-29-ON.png)](docs/comparisons/Thief-29-ON.png) |

### Anima 3.8B · Portrait · LoRA 1.0

| AutoLoRA off | AutoLoRA on |
| :---: | :---: |
| [![Anima 3.8B · Portrait · AutoLoRA off](docs/comparisons/Portrait-38-OFF.png)](docs/comparisons/Portrait-38-OFF.png) | [![Anima 3.8B · Portrait · AutoLoRA on](docs/comparisons/Portrait-38-ON.png)](docs/comparisons/Portrait-38-ON.png) |

Base 1.0 needs no remapping. The two images in each control pair are pixel-for-pixel identical.

### Anima Base 1.0 · Portrait · LoRA 1.0

| AutoLoRA off | AutoLoRA on |
| :---: | :---: |
| [![Anima Base 1.0 · Portrait · AutoLoRA off](docs/comparisons/Portrait-10-OFF.png)](docs/comparisons/Portrait-10-OFF.png) | [![Anima Base 1.0 · Portrait · AutoLoRA on](docs/comparisons/Portrait-10-ON.png)](docs/comparisons/Portrait-10-ON.png) |

### Anima Base 1.0 · Thief · LoRA 0.5

| AutoLoRA off | AutoLoRA on |
| :---: | :---: |
| [![Anima Base 1.0 · Thief · AutoLoRA off](docs/comparisons/Thief-10-OFF.png)](docs/comparisons/Thief-10-OFF.png) | [![Anima Base 1.0 · Thief · AutoLoRA on](docs/comparisons/Thief-10-ON.png)](docs/comparisons/Thief-10-ON.png) |

</details>

## Install

Version 2.0 runs at startup and adds no nodes. Disable the previous installation before installing this version. Restart ComfyUI to enable or disable AutoLoRA.

1. Search ComfyUI Manager for **anima-autolora** by **weazzylee**. Select **Anima AutoLoRA — LoRA Compatibility for 2.9B & 3.8B** and click **Install** if available.
2. If installation is unavailable, use the GitHub instructions below.
3. Disable other Anima block remappers and any standalone copy of AutoLoRA, then restart ComfyUI.

**GitHub installation** — Use **Install via Git URL** with `https://github.com/weazzylee/ComfyUI-Anima-Toolkit.git` or run this command inside `ComfyUI/custom_nodes`.

```sh
git clone https://github.com/weazzylee/ComfyUI-Anima-Toolkit.git
```

AutoLoRA requires no additional pip packages. Use one installation method. Download model weights and LoRAs separately.

## Try it with your existing workflow

AutoLoRA works with **Load LoRA**, **Load LoRA (Model Only)** and third-party nodes that call `comfy.sd.load_lora_for_models`.

1. Open your existing workflow, select a supported Anima model and load your LoRA as usual.
2. For a direct comparison, keep the same trigger words, LoRA strength, prompt and seed.
3. Check the console for `[AnimaAutoLoRA] 28 -> 40`, `28 -> 52` or `40 -> 52` on a fresh load. Matching depths are left alone.

## Why remap?

Depth expansion inserts blocks between inherited ones. For example, Base block 10 corresponds to block 15 on 2.9B and block 20 on 3.8B. A normal loader can accept the shapes and still target the wrong blocks. AutoLoRA renames keys in memory and leaves inserted blocks untouched.

| Source → target | Mapping |
| --- | --- |
| Base → 2.9B | 28 → 40 |
| Base → 3.8B | 28 → 40 → 52 |
| 2.9B → 3.8B | 40 → 52 |

### Compatibility and limitations

- AutoLoRA supports paired Kohya `lora_unet_blocks_N_` down/up and `diffusion_model.blocks.N.` A/B tensors. Requires a pair at every consecutive source index. Mixed formats, gaps, reverse routes and unknown depths pass through unchanged. Standard ComfyUI may still apply matching keys.
- A partial larger LoRA covering exactly the first 28 or 40 blocks is ambiguous. Source depth is inferred from keys. Verify results before batch work.
- The extension wraps `comfy.sd.load_lora_for_models` process-wide and checks for ComfyUI's Anima class before remapping. Loaders bypassing that function are outside its scope. No model files are edited.


## Credits and license

Thanks to [Lakeside529](https://github.com/Lakeside529/ComfyUI-Anima-3.8B-LoRA-Bridge), [KitagawaCoding](https://github.com/KitagawaCoding/ComfyUI-Anima-3.8B-loraPatch), [InCubby](https://github.com/InCubby/ComfyUI-Anima2.9B-LoraPatcher) and [sparklingcoffee777](https://github.com/sparklingcoffee777/ComfyUI-Anima-2.9B-loraPatch) for documenting and implementing block remapping. The insertion positions were cross-checked against local model weights. Model and extension authors retain their respective rights.

[GPL-3.0](LICENSE) for AutoLoRA.

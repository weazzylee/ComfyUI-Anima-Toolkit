# Anima AutoLoRA — совместимость LoRA с 2.9B и 3.8B

С AutoLoRA можно использовать LoRA от Anima Base 1.0 на моделях 2.9B и 3.8B, а LoRA от 2.9B — на 3.8B. Переобучение не требуется. AutoLoRA переназначает веса в памяти, сохраняя исходные файлы LoRA.

[English](README.md) · [Comfy Registry](https://registry.comfy.org/nodes/anima-autolora) · [Установка](#установка) · [Сообщить о проблеме](https://github.com/weazzylee/ComfyUI-Anima-Toolkit/issues)

## Как AutoLoRA влияет на персонажа

В обоих кадрах загружена одна и та же LoRA. Слева работает стандартный загрузчик ComfyUI, справа AutoLoRA переназначает веса. На портрете 2.9B обратите внимание на пирсинг и перекрёстные ремни костюма.

### Anima 2.9B · Портрет · LoRA 1.0

| Без AutoLoRA | С AutoLoRA |
| :---: | :---: |
| [![Anima 2.9B · Портрет · Без AutoLoRA](docs/comparisons/Portrait-29-OFF.png)](docs/comparisons/Portrait-29-OFF.png) | [![Anima 2.9B · Портрет · С AutoLoRA](docs/comparisons/Portrait-29-ON.png)](docs/comparisons/Portrait-29-ON.png) |

### Anima 3.8B · Воровка · LoRA 0.5

| Без AutoLoRA | С AutoLoRA |
| :---: | :---: |
| [![Anima 3.8B · Воровка · Без AutoLoRA](docs/comparisons/Thief-38-OFF.png)](docs/comparisons/Thief-38-OFF.png) | [![Anima 3.8B · Воровка · С AutoLoRA](docs/comparisons/Thief-38-ON.png)](docs/comparisons/Thief-38-ON.png) |

В каждой паре совпадают промпты, вес LoRA и настройки генерации. Все кадры сгенерированы в **832 × 1216** с seed **123456**.

<details>
<summary>Ещё четыре пары — другие сюжеты и контрольные кадры Base 1.0</summary>

### Anima 2.9B · Воровка · LoRA 0.5

| Без AutoLoRA | С AutoLoRA |
| :---: | :---: |
| [![Anima 2.9B · Воровка · Без AutoLoRA](docs/comparisons/Thief-29-OFF.png)](docs/comparisons/Thief-29-OFF.png) | [![Anima 2.9B · Воровка · С AutoLoRA](docs/comparisons/Thief-29-ON.png)](docs/comparisons/Thief-29-ON.png) |

### Anima 3.8B · Портрет · LoRA 1.0

| Без AutoLoRA | С AutoLoRA |
| :---: | :---: |
| [![Anima 3.8B · Портрет · Без AutoLoRA](docs/comparisons/Portrait-38-OFF.png)](docs/comparisons/Portrait-38-OFF.png) | [![Anima 3.8B · Портрет · С AutoLoRA](docs/comparisons/Portrait-38-ON.png)](docs/comparisons/Portrait-38-ON.png) |

На Base 1.0 переназначение не требуется. В обеих контрольных парах изображения совпадают пиксель в пиксель.

### Anima Base 1.0 · Портрет · LoRA 1.0

| Без AutoLoRA | С AutoLoRA |
| :---: | :---: |
| [![Anima Base 1.0 · Портрет · Без AutoLoRA](docs/comparisons/Portrait-10-OFF.png)](docs/comparisons/Portrait-10-OFF.png) | [![Anima Base 1.0 · Портрет · С AutoLoRA](docs/comparisons/Portrait-10-ON.png)](docs/comparisons/Portrait-10-ON.png) |

### Anima Base 1.0 · Воровка · LoRA 0.5

| Без AutoLoRA | С AutoLoRA |
| :---: | :---: |
| [![Anima Base 1.0 · Воровка · Без AutoLoRA](docs/comparisons/Thief-10-OFF.png)](docs/comparisons/Thief-10-OFF.png) | [![Anima Base 1.0 · Воровка · С AutoLoRA](docs/comparisons/Thief-10-ON.png)](docs/comparisons/Thief-10-ON.png) |

</details>

## Установка

Версия 2.0 запускается вместе с ComfyUI и не добавляет нод. Перед установкой отключите предыдущую копию. После включения или отключения AutoLoRA перезапустите ComfyUI.

1. В ComfyUI Manager найдите **anima-autolora** от **weazzylee**. Выберите **Anima AutoLoRA — LoRA Compatibility for 2.9B & 3.8B** и нажмите **Install**, если кнопка доступна.
2. Если установка недоступна, используйте GitHub по инструкции ниже.
3. Отключите другие расширения для переназначения блоков Anima и отдельную копию AutoLoRA, затем перезапустите ComfyUI.

**Установка с GitHub** — используйте **Install via Git URL** с адресом `https://github.com/weazzylee/ComfyUI-Anima-Toolkit.git` или выполните команду в папке `ComfyUI/custom_nodes`.

```sh
git clone https://github.com/weazzylee/ComfyUI-Anima-Toolkit.git
```

Самому расширению не нужны дополнительные пакеты pip. Выберите один способ установки. Веса моделей и LoRA скачиваются отдельно.

## Как использовать AutoLoRA в своём workflow

AutoLoRA работает с **Load LoRA**, **Load LoRA (Model Only)** и сторонними нодами, которые вызывают `comfy.sd.load_lora_for_models`.

1. Откройте свой workflow, выберите поддерживаемую модель Anima и загрузите LoRA как обычно.
2. Для сравнения сохраните те же триггеры, вес LoRA, промпт и сид.
3. При первой загрузке с переназначением проверьте консоль. В журнале появится `[AnimaAutoLoRA] 28 -> 40`, `28 -> 52` или `40 -> 52`. Если число блоков совпадает, AutoLoRA сохраняет исходную нумерацию.

## Зачем переназначать блоки?

При расширении модели новые блоки вставляются между существующими. Например, блоку 10 в Base соответствует блок 15 в 2.9B и блок 20 в 3.8B. Даже если размеры тензоров совпадают, обычный загрузчик может применить веса к другим блокам. AutoLoRA меняет имена ключей в памяти и оставляет новые блоки без изменений.

| Исходная модель → целевая | Перенос блоков |
| --- | --- |
| Base → 2.9B | 28 → 40 |
| Base → 3.8B | 28 → 40 → 52 |
| 2.9B → 3.8B | 40 → 52 |

### Совместимость и ограничения

- AutoLoRA поддерживает пары тензоров down/up в формате Kohya `lora_unet_blocks_N_` и A/B в формате `diffusion_model.blocks.N.`. Для каждого исходного блока нужна полная пара, нумерация должна идти без пропусков. При смешанных форматах, пропусках, обратном переносе и неизвестном числе блоков AutoLoRA передаёт веса без изменений. ComfyUI всё равно может применить совпадающие ключи.
- Расширение определяет число блоков по ключам. Если LoRA большой модели обучена только на первых 28 или 40 блоках, её можно ошибочно принять за LoRA меньшей модели. Проверьте результат перед пакетной генерацией.
- Расширение перехватывает вызовы `comfy.sd.load_lora_for_models` во всём процессе ComfyUI и перед переназначением проверяет, относится ли модель к классу Anima. На загрузчики, которые обходят эту функцию, расширение не действует. Файлы моделей остаются без изменений.


## Благодарности и лицензия

Спасибо [Lakeside529](https://github.com/Lakeside529/ComfyUI-Anima-3.8B-LoRA-Bridge), [KitagawaCoding](https://github.com/KitagawaCoding/ComfyUI-Anima-3.8B-loraPatch), [InCubby](https://github.com/InCubby/ComfyUI-Anima2.9B-LoraPatcher) и [sparklingcoffee777](https://github.com/sparklingcoffee777/ComfyUI-Anima-2.9B-loraPatch) за описание и реализацию переноса блоков. Мы сверили позиции новых блоков с локальными весами моделей. Авторы моделей и расширений сохраняют права на свои работы.

Лицензия расширения — [GPL-3.0](LICENSE).

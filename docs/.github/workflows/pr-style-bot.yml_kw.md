# Keywords: pr-style-bot.yml

**File**: `.github/workflows/pr-style-bot.yml`
**Keywords extracted**: 5

---

## Keyword Index

### `bot_token`

Occurrences: 1

Context: ... style_command_type: "default"     secrets:       bot_token: ${{ secrets.HF_STYLE_BOT_ACTION }} ...

[View in documentation](pr-style-bot.yml_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ests: write  jobs:   style:     uses: huggingface/huggingface_hub/.github/workflows/style-bot-action.yml@main     w...

[View in documentation](pr-style-bot.yml_docs.md)

### `issue_comment`

Occurrences: 1

Context: ...ment "@bot /style" on a PR name: Style Bot  on:   issue_comment:     types: [created]  permissions:   pull-reques...

[View in documentation](pr-style-bot.yml_docs.md)

### `python_quality_dependencies`

Occurrences: 1

Context: ...rkflows/style-bot-action.yml@main     with:       python_quality_dependencies: "[quality]"       style_command_type: "default" ...

[View in documentation](pr-style-bot.yml_docs.md)

### `style_command_type`

Occurrences: 1

Context: ...   python_quality_dependencies: "[quality]"       style_command_type: "default"     secrets:       bot_token: ${{ secr...

[View in documentation](pr-style-bot.yml_docs.md)


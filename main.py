from pathlib import Path
answer = "I’m not a snooze machine — I’m a snooze *engine* that’s been running on caffeine since 2020."
output_path = Path('/output/entry.txt')
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(answer, encoding='utf-8')

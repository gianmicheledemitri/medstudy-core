import os
import sys

def organize_notes(folder_path):
    if not os.path.exists(folder_path):
        print(f"Cartella '{folder_path}' non trovata.")
        return

    files = [f for f in os.listdir(folder_path) if f.endswith(('.txt', '.md'))]
    index_lines = ["# Indice Argomenti di Studio\n"]

    for idx, filename in enumerate(sorted(files), 1):
        topic = os.path.splitext(filename)[0].replace("_", " ").title()
        index_lines.append(f"{idx}. **{topic}** - File: `{filename}`")

    output_path = os.path.join(folder_path, "INDICE_STUDIO.md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines))

    print(f"Indice generato con successo in: {output_path}")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    organize_notes(target)

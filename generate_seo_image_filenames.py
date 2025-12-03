# generate_seo_image_filenames.py
import os
import json
from dotenv import load_dotenv
import anthropic

load_dotenv()

class UniqueFilenameGenerator:
    def __init__(self, existing_filenames_path="seo-filenames.txt"):
        base_dir = os.path.dirname(__file__)
        self.existing_filenames_path = os.path.join(base_dir, existing_filenames_path)
        # Load existing filenames from a .txt file (much easier to maintain)
        if os.path.exists(self.existing_filenames_path):
            with open(self.existing_filenames_path, "r", encoding="utf-8") as f:
                self.existing_filenames = [line.strip() for line in f if line.strip()]
        else:
            self.existing_filenames = []

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found – set it in .env or environment variable")

        self.client = anthropic.Anthropic(api_key=api_key)

    def generate_new_filenames(self, num=10):
        base_dir = os.path.dirname(__file__)
        prompt_path = os.path.join(base_dir, 'master_prompt.txt')
        # Read master prompt (with {num} and {existing_list})
        with open(prompt_path, 'r', encoding="utf-8") as f:
            prompt_template = f.read()

        prompt = prompt_template.format(
            num=num,
            existing_list=json.dumps(self.existing_filenames, ensure_ascii=False, indent=2)
        )

        response = self.client.messages.create(
            model="claude-3-haiku-20240307",
            system="You are a precise and rule-following SEO assistant for Neobotanik.",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000
        )

        content = response.content[0].text.strip()

        # Sometimes the model wraps the output in code-block – remove it automatically
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        # Extract JSON array if wrapped in explanatory text
        start = content.find('[')
        end = content.rfind(']') + 1
        if start != -1 and end > start:
            content = content[start:end]

        try:
            new_filenames_list = json.loads(content)
        except json.JSONDecodeError as e:
            print("JSON error – raw output from model:")
            print(content)
            raise e

        # Normalize Danish characters to avoid æ, ø, å
        def normalize_danish(name):
            return name.replace('æ', 'ae').replace('ø', 'oe').replace('å', 'aa')

        new_filenames_list = [normalize_danish(name) for name in new_filenames_list]

        # Validation: ensures no duplicates sneak in
        actually_new = [name for name in new_filenames_list
                        if name not in self.existing_filenames]

        return actually_new


if __name__ == "__main__":
    base_dir = os.path.dirname(__file__)
    generator = UniqueFilenameGenerator(os.path.join(base_dir, "seo-filenames.txt"))
    new_names = generator.generate_new_filenames(num=15)

    print(f"\n{len(new_names)} new unique filenames generated:\n")
    for name in new_names:
        print(name)

    # Bonus: add automatically to your txt file
    with open(os.path.join(base_dir, "seo-filenames.txt"), "a", encoding="utf-8") as f:
        for name in new_names:
            f.write(name + "\n")
    print("\nAdded to seo-filenames.txt")
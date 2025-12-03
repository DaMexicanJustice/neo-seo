import os

class ImageRenamer:
    def __init__(self, names_list, path):
        self.names_list = names_list
        self.path = path
        self.image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp')

    def rename_images(self):
        if not os.path.isdir(self.path):
            raise ValueError(f"Provided path '{self.path}' is not a valid directory")

        files = os.listdir(self.path)
        images = [f for f in files if f.lower().endswith(self.image_extensions)]
        images.sort()  # Sort images alphabetically for consistent renaming order

        if len(images) > len(self.names_list):
            raise ValueError("Not enough names in the list to rename all images")

        for i, img in enumerate(images):
            old_path = os.path.join(self.path, img)
            extension = os.path.splitext(img)[1]
            new_name = self.names_list[i] + extension
            new_path = os.path.join(self.path, new_name)
            os.rename(old_path, new_path)
            print(f"Renamed {img} to {new_name}")

if __name__ == "__main__":
    # Provide the path to a text file containing one name per line
    names_file = "names.txt"  # Change this to your file path
    path = "."  # Directory containing images, change if needed

    try:
        with open(names_file, 'r') as f:
            names = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: {names_file} not found. Please create a text file with one name per line.")
        exit(1)

    renamer = ImageRenamer(names, path)
    renamer.rename_images()
import glob
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps


class Digitizer:
    def __init__(self, filepath):
        self.filepath = filepath
        self.img = Image.open(filepath).convert('RGBA')

    def adjust_contrast(self, amount=1.5):
        enhancer = ImageEnhance.Contrast(self.img)
        self.img = enhancer.enhance(amount)

    def make_grayscale(self):
        self.img = ImageOps.grayscale(self.img)
        self.img = self.img.convert('RGBA')

    def make_upside_down(self):
        print('make upside down!!')
        self.img = self.img.rotate(180)

    def make_thumbnail_size(self, size=(128, 128)):
        self.img.thumbnail(size)

    def make_square(self, size=200):
        print('make it a square')
        (w, h) = self.img.size
        if w > h:
            print('Landscape')
            x = (w - h) * 0.5
            y = 0
            box = (x, y, h + x, h + y)
        else:
            print('Portrait')
            x = 0
            y = (h - w) * 0.5
            box = (x, y, x + w, y + w)
        self.img = self.img.resize((size, size), box=box)

    def add_watermark(self):
        font = ImageFont.truetype('ibm-plex-mono.ttf', 24)
        drawer = ImageDraw.Draw(self.img)

        drawer.multiline_text((32, 32), 'Test\nwatermark', font=font, fill=(255, 0, 0, 100))

    def convert_to_ascii(self):
      font_size = 10
      letters = " .:-=+*#%@"
      font = ImageFont.truetype('ibm-plex-mono.ttf', font_size)

      cell_width = max(1, round(font.getlength('M')))
      width, height = self.img.size
      new_width = max(1, width // cell_width)
      new_height = max(1, height // font_size)

      self.make_grayscale()
      self.adjust_contrast(2.5)
      self.img = self.img.resize(
          (new_width, new_height),
          Image.Resampling.LANCZOS,
      )

      final_size = (new_width * cell_width, new_height * font_size)
      ascii_img = Image.new('RGBA', final_size, color='black')
      drawer = ImageDraw.Draw(ascii_img)

      for x in range(new_width):
          for y in range(new_height):
              brightness = self.img.getpixel((x, y))[0] / 255
              letter_num = round(brightness * (len(letters) - 1))
              position = (x * cell_width, y * font_size)
              drawer.text(
                  position,
                  letters[letter_num],
                  font=font,
                  fill=(255, 255, 255, 255),
              )

      self.img = ascii_img

    def save(self, output_filepath):
        print(f"Saved to: {output_filepath}")
        if self.filepath.endswith('.jpg'):
            self.img = self.img.convert('RGB')

        self.img.save(output_filepath)

if __name__ == '__main__':
  inputs = glob.glob('./inputs/*')

  os.makedirs('outputs', exist_ok=True)

  for filepath in inputs:
      output = filepath.replace('inputs', 'outputs')

      image = Digitizer(filepath)
      image.convert_to_ascii()
      image.save(output)

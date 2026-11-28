<h1 align="center">🐍 Learn Python by Example</h1>

<p align="center">
  <strong>30 assignment questions · 30 runnable solutions</strong><br>
  Draw with Turtle, process images with Pillow, explore datasets, and build Python applications.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#solution-index">Browse questions</a> ·
  <a href="#datasets-and-application-projects">Jump to projects</a> ·
  <a href="ASSIGNMENT.docx">Original assignment</a>
</p>

---

## Quick start

Use Python 3.10 or later. From the project folder, install the packages used for image processing, data analysis, and plotting. Then run a solution by its filename.

```bash
python -m pip install -r requirements.txt
python solutions/question_06_oop_basics.py
```

> [!TIP]
> Try Question 6 to see an example of classes and objects in the terminal. For programs that take a file or folder, append `--help` to see their options. Turtle and Tkinter examples need a graphical desktop with Tk support.

Each question includes a step-by-step explanation of the script and a real-life example with inputs or an outcome you can picture. The short code samples illustrate part of each solution. Follow the Python link for the full script and its imports.

When you see `if __name__ == "__main__":` near the bottom of a script, start reading there to find what runs first. The `def` blocks above it define functions, which do their work when the script calls them. In a function definition, `name: str` and `-> None` are type hints that describe the expected input and whether the function returns a value.

## Solution index

Select a topic to read the question and its walkthrough, or open the full Python solution directly.

### 📘 Foundations · Questions 01–10

| # | Question and walkthrough | Source |
|---:|---|---|
| 01 | [Turtle basics](#question-1-turtle-module-basics) | [Python ↗](solutions/question_01_turtle_basics.py) |
| 02 | [Digital images](#question-2-digital-images) | [Python ↗](solutions/question_02_digital_images.py) |
| 03 | [Image formats](#question-3-common-image-formats) | [Python ↗](solutions/question_03_image_formats.py) |
| 04 | [Image-processing operations](#question-4-image-processing-and-five-operations) | [Python ↗](solutions/question_04_image_processing_operations.py) |
| 05 | [RGB to grayscale](#question-5-rgb-and-grayscale-conversion) | [Python ↗](solutions/question_05_rgb_to_grayscale.py) |
| 06 | [OOP basics](#question-6-class-object-attributes-and-methods) | [Python ↗](solutions/question_06_oop_basics.py) |
| 07 | [Inheritance](#question-7-types-of-inheritance) | [Python ↗](solutions/question_07_inheritance_types.py) |
| 08 | [Polymorphism and overloading](#question-8-polymorphism-and-operator-overloading) | [Python ↗](solutions/question_08_polymorphism_operator_overloading.py) |
| 09 | [Abstract classes](#question-9-abstract-classes) | [Python ↗](solutions/question_09_abstract_classes.py) |
| 10 | [Exception handling](#question-10-exception-handling-blocks) | [Python ↗](solutions/question_10_exception_handling.py) |

### 🛠️ Programming practice · Questions 11–18

| # | Question and walkthrough | Source |
|---:|---|---|
| 11 | [Turtle shapes](#question-11-turtle-graphics-programming) | [Python ↗](solutions/question_11_turtle_shapes.py) |
| 12 | [Image manipulation](#question-12-image-manipulation) | [Python ↗](solutions/question_12_image_manipulation.py) |
| 13 | [Cropping and enhancement](#question-13-image-cropping-and-enhancement) | [Python ↗](solutions/question_13_image_cropping_enhancement.py) |
| 14 | [Student class](#question-14-oop-programming-with-student) | [Python ↗](solutions/question_14_student_oop.py) |
| 15 | [Employee inheritance](#question-15-inheritance-programming-with-employee) | [Python ↗](solutions/question_15_employee_inheritance.py) |
| 16 | [Division exceptions](#question-16-exception-handling-programming) | [Python ↗](solutions/question_16_division_exception_handling.py) |
| 17 | [Complex-number addition](#question-17-operator-overloading-with-complex-numbers) | [Python ↗](solutions/question_17_complex_operator_overloading.py) |
| 18 | [Two worker threads](#question-18-multithreading-programming) | [Python ↗](solutions/question_18_multithreading_numbers.py) |

### 🚀 Datasets and projects · Questions 19–30

| # | Question and walkthrough | Source |
|---:|---|---|
| 19 | [Student-performance EDA](#question-19-student-performance-dataset) | [Python ↗](solutions/question_19_student_performance_eda.py) |
| 20 | [Sales EDA](#question-20-sales-dataset-preparation-and-eda) | [Python ↗](solutions/question_20_sales_eda.py) |
| 21 | [Weather EDA](#question-21-weather-dataset-eda) | [Python ↗](solutions/question_21_weather_eda.py) |
| 22 | [Plant-image preparation](#question-22-image-dataset-scenario) | [Python ↗](solutions/question_22_plant_image_dataset_preparation.py) |
| 23 | [Employee EDA](#question-23-eda-for-an-employee-dataset) | [Python ↗](solutions/question_23_employee_eda.py) |
| 24 | [X-ray preprocessing](#question-24-image-classification-scenario) | [Python ↗](solutions/question_24_xray_preprocessing_pipeline.py) |
| 25 | [Student GUI](#question-25-gui-based-student-management-system) | [Python ↗](solutions/question_25_student_management_gui.py) |
| 26 | [Client-server program](#question-26-client-server-programming) | [Python ↗](solutions/question_26_client_server.py) |
| 27 | [Request-processing threads](#question-27-multithreading-scenario) | [Python ↗](solutions/question_27_multithreading_user_requests.py) |
| 28 | [Robust image processor](#question-28-robust-image-processing-system) | [Python ↗](solutions/question_28_robust_image_processor.py) |
| 29 | [Customer-purchase EDA](#question-29-customer-purchasing-behavior-eda) | [Python ↗](solutions/question_29_customer_purchase_eda.py) |
| 30 | [Image Dataset Management System](#question-30-python-based-image-dataset-management-system) | [Python ↗](solutions/question_30_image_dataset_management_system.py) |

---

## Foundations

### Question 1 Turtle module basics

> Explain the turtle module in Python. Write the basic steps required to create a simple graphical drawing using turtle.

The `turtle` module is a beginner-friendly graphics library included with Python. A turtle object behaves like a pen: moving it draws a line, while turning it changes the direction of later movement. The `Screen` object represents the window and controls properties such as its title and background.

The basic sequence is to import `turtle`, create a screen, create a turtle, configure its pen, issue movement commands, and finally enter the screen's event loop. A square is created by repeating the same movement and 90-degree turn four times:

```python
pen = turtle.Turtle()
for _ in range(4):
    pen.forward(120)
    pen.right(90)
screen.mainloop()
```

**Code walkthrough**

1. When you run the file, Python calls `draw_square()`. The default `side_length` is `120`. `turtle.Screen()` opens the window and `turtle.Turtle()` creates the pen that draws in it.
2. `pen.color("navy", "skyblue")` sets the outline and fill colors. Between `begin_fill()` and `end_fill()`, `range(4)` repeats the same move four times. Each `forward(side_length)` draws one side and each `right(90)` points the pen along the next side. The `_` means the loop counter is unused.
3. `hideturtle()` hides the cursor after drawing. `screen.mainloop()` waits for window events so you can see the finished square until you close the window.

**Real-life example.** To sketch an outline of a square garden bed on a plan, draw four equal edges and turn 90 degrees at each corner. Calling `draw_square(60)` keeps that shape and draws it with half-length sides.

[Complete answer and runnable drawing](solutions/question_01_turtle_basics.py)

### Question 2 Digital images

> What are digital images? Explain the concepts of pixels, resolution, color channels, RGB, and grayscale images.

A digital image is a rectangular grid of pixels. A pixel is the smallest addressable picture element and stores numeric intensity values. Resolution is normally written as width x height, such as 1920 x 1080; it describes the number of pixels, not by itself the physical print size or visual quality.

A channel is one component of the stored color information. RGB images have red, green, and blue channels. With 8 bits per channel, each component normally ranges from 0 to 255, so `(255, 0, 0)` is bright red and `(255, 255, 255)` is white. A grayscale image stores one luminance value per pixel: 0 is black, 255 is white, and intermediate values are shades of gray.

```python
image = Image.new("RGB", (3, 2))
image.putpixel((0, 0), (255, 0, 0))
gray = image.convert("L")
print(image.size, image.getbands(), gray.getbands())
```

**Code walkthrough**

1. `Image.new("RGB", (3, 2))` creates a blank canvas with three columns and two rows, for six pixels total. `image.load()` gives the code access to the individual pixels.
2. Each assignment uses coordinates starting at zero. For example, `pixels[1, 0] = (0, 255, 0)` makes the middle pixel in the top row green. The outer `y` loop moves row by row, and the inner `x` loop prints each pixel across that row.
3. `image.convert("L")` creates a grayscale copy, where each pixel has a single brightness value. `getbands()` shows the switch from three channels to one, and `list(grayscale.getdata())` displays all six brightness values.

**Real-life example.** Zoom far into a phone photo until individual colored squares appear. Each square is a pixel like the ones in this tiny canvas. The sample's top-right blue pixel has RGB values `(0, 0, 255)` and becomes a single dark-gray value after conversion.

[Complete pixel and channel demonstration](solutions/question_02_digital_images.py)

### Question 3 Common image formats

> Explain the different common image formats such as JPEG, PNG, BMP, and GIF. Compare them based on compression, quality, and suitable applications.

- **JPEG** uses lossy compression. It creates small files and is well suited to photographs, but high compression introduces artifacts. It does not support an alpha transparency channel.
- **PNG** uses lossless compression and supports alpha transparency. It preserves text and edges, which makes it suitable for screenshots, diagrams, logos, and intermediate editing files.
- **BMP** commonly stores pixels without effective compression. It is simple and exact but usually much larger than JPEG or PNG, so it is uncommon for web delivery.
- **GIF** stores palette images with at most 256 colors per frame. It supports animation and simple transparency, making it useful for short animations and simple graphics rather than detailed photographs.

The program stores the comparison as structured dictionaries and prints compression, quality, special capabilities, and suitable uses for each format.

**Code walkthrough**

1. `FORMATS` is a list holding four dictionaries. Each dictionary stores one format's information as named fields, such as `"compression"` and `"best_use"`.
2. `for item in FORMATS` reads one dictionary at a time. `item['format']` gets its name, while `item['compression']` gets its compression description. In an f-string, Python replaces each `{...}` with the value inside it.
3. `print_comparison()` prints the stored information. Add another dictionary using the same field names and the loop will display it automatically.

**Real-life example.** A café building a menu page might use JPEG for a food photo to keep the file small and PNG for a logo that needs a transparent background. The program's `Suitable for` lines help decide which format fits each asset.

[Complete format comparison program](solutions/question_03_image_formats.py)

### Question 4 Image processing and five operations

> What is image processing? Explain any five basic image-processing operations that can be performed using Python.

Image processing is the use of algorithms to transform, improve, measure, or extract information from digital images. Five fundamental operations are:

1. **Resize:** changes the pixel dimensions, often to meet model or display requirements.
2. **Crop:** selects a rectangular region and discards pixels outside it.
3. **Rotate:** changes orientation; using `expand=True` prevents the rotated corners from being clipped.
4. **Color conversion:** changes the representation, such as RGB to grayscale.
5. **Enhancement/filtering:** changes brightness, contrast, sharpness, noise, or edges.

```python
image.resize((300, 300))
image.crop((left, top, right, bottom))
image.rotate(45, expand=True)
image.convert("L")
ImageEnhance.Contrast(image).enhance(1.4)
```

**Code walkthrough**

1. `argparse` reads your input filename and optional `--output-dir`. `mkdir(parents=True, exist_ok=True)` creates the destination and any missing parent folders. `with Image.open(...)` closes the source file when the block finishes.
2. `source.convert("RGB")` gives the operations a common color mode. `image.size` provides width and height. The crop coordinates use `//` for whole-pixel positions at one-quarter and three-quarters of each dimension, selecting the middle of the image.
3. The first four outputs each start from `image` and save the result of one operation. The fifth starts from `image` as well, increases contrast by a factor of `1.4`, and sharpens that version before saving it. The prefixes `01` through `05` make the files easy to compare.

**Real-life example.** For an online shoe listing, run the script on a product photo. Compare the square preview, the center crop, the rotated copy, the grayscale version, and the sharpened version side by side in `processed_q04/`.

[Complete five-operation Pillow program](solutions/question_04_image_processing_operations.py)

### Question 5 RGB and grayscale conversion

> Explain the difference between RGB and grayscale images. Write a Python program to convert an RGB image into grayscale using the PIL/Pillow library.

RGB stores three values per pixel and represents color. Grayscale stores a single brightness value, so it requires less data and can simplify algorithms that do not need color. A proper grayscale conversion uses a luminance-weighted combination because human vision is more sensitive to green than blue; Pillow performs this conversion with `convert("L")`.

```python
with Image.open(input_path) as source:
    rgb_image = source.convert("RGB")
    grayscale_image = rgb_image.convert("L")
    grayscale_image.save(output_path)
```

**Code walkthrough**

1. The command line takes an input path and an optional output path. The `nargs="?"` setting lets you leave the second path out, in which case the script uses `grayscale.png`.
2. Inside `with Image.open(input_path)`, the first conversion puts the image into RGB. The second, `rgb_image.convert("L")`, turns each pixel's three color values into one brightness value with Pillow's built-in weighting.
3. `grayscale_image.save(output_path)` writes the new picture. `output_path.resolve()` turns the path into a full location so you can find it after the script finishes.

**Real-life example.** Run `python solutions/question_05_rgb_to_grayscale.py poster.jpg poster_gray.png` to make a grayscale preview of a flyer for black-and-white printing. The preview helps you see whether the lettering still stands out when the colors become shades of gray.

[Complete command-line conversion program](solutions/question_05_rgb_to_grayscale.py)

### Question 6 Class object attributes and methods

> Explain the concepts of class, object, attributes, and methods in Python with a suitable example.

A **class** is a blueprint defining state and behavior. An **object** is one instance of that blueprint. **Attributes** store state, and **methods** are class-defined functions that operate on an object's state. `self` refers to the current object. The constructor `__init__` initializes new objects.

In the answer, `BankAccount` is the class, `alice_account` is an object, `owner` and `balance` are instance attributes, `bank_name` is a class attribute, and `deposit()` and `withdraw()` are methods.

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
```

**Code walkthrough**

1. `BankAccount("Alice", 1000)` calls `__init__()` to put `"Alice"` in `self.owner` and `1000` in `self.balance`. Bob's object gets its own values. Both can read the `bank_name` defined on the class.
2. When you call `alice_account.deposit(250)`, `self` refers to Alice's account. The method checks that the deposit is positive and then adds it to her balance with `+=`. `bob_account.withdraw(100)` checks his balance before subtracting with `-=`.
3. `display()` reads one account's stored values. The `:.2f` format shows its balance with two decimal places.

**Real-life example.** Alice starts with ₹1,000 and deposits ₹250. Bob starts with ₹500 and withdraws ₹100. The script displays ₹1,250.00 for Alice and ₹400.00 for Bob because each transaction updates the account it was called on.

[Complete OOP example with validation](solutions/question_06_oop_basics.py)

### Question 7 Types of inheritance

> What is inheritance in Python? Explain single, multilevel, multiple, and hierarchical inheritance with examples.

Inheritance lets a child class reuse and extend a parent class. It reduces duplication and supports substituting specialized objects where a parent type is expected.

- **Single inheritance:** one child has one parent, such as `Dog(Animal)`.
- **Multilevel inheritance:** inheritance forms a chain, such as `LivingThing -> Person -> Teacher`.
- **Multiple inheritance:** one child has multiple direct parents, such as `SmartPhone(Camera, Phone)`. Python's method-resolution order determines where attributes are found.
- **Hierarchical inheritance:** multiple children share one parent, such as `Circle(Shape)` and `Rectangle(Shape)`.

```python
class Camera:
    def take_photo(self): ...

class Phone:
    def call(self): ...

class SmartPhone(Camera, Phone):
    pass
```

**Code walkthrough**

1. `class Dog(Animal)` gives `Dog` one parent. Its own `speak()` method replaces the inherited version, so `Dog().speak()` returns `"Woof"`.
2. `Teacher` inherits from `Person`, which inherits from `LivingThing`. A teacher object can therefore call `teach()`, `introduce()`, and `status()`, even though those methods are defined at different levels.
3. `SmartPhone` has two parents and can use both `take_photo()` and `call()`. The `pass` line leaves the class body empty. `SmartPhone.mro()` lists the classes Python searches for methods. In the final example, two child classes, `Circle` and `Rectangle`, share one parent and both get `color()` from `Shape`.

**Real-life example.** A smartphone in a store's catalog can have both camera and calling features. The example models those features in `Camera` and `Phone` and combines them in `SmartPhone`, so one object can respond to both actions.

[Complete examples of all four inheritance types](solutions/question_07_inheritance_types.py)

### Question 8 Polymorphism and operator overloading

> Explain polymorphism and operator overloading in Python. Demonstrate operator overloading using the `__add__()` method.

Polymorphism means the same operation can work with different object types. For example, a function can call `area()` on a `Circle` or a `Rectangle` without containing type-specific branches. Python often calls this duck typing: the supported behavior matters more than the exact class.

Operator overloading defines an operator's behavior for a custom type. The special method `__add__` implements `+`. It should return `NotImplemented` for unsupported operand types so Python can try reflected operations or raise a clear `TypeError`.

```python
def __add__(self, other):
    if not isinstance(other, Vector):
        return NotImplemented
    return Vector(self.x + other.x, self.y + other.y)
```

**Code walkthrough**

1. `Circle` stores a radius and uses `pi * radius**2` for area. `Rectangle` stores width and height and multiplies them. `print_area(shape)` calls `shape.area()` in both cases. The object you pass in supplies the right calculation.
2. `@dataclass(frozen=True)` gives `Vector` a constructor for `x` and `y` and prevents changing those fields after creation. When Python evaluates `first + second`, it calls `first.__add__(second)`.
3. The method checks the other operand with `isinstance()`. For a second vector, it adds matching components and returns a new `Vector`. For an unsupported type, `NotImplemented` tells Python to look for another way to handle the operator.

**Real-life example.** A robot moves two tiles east and three north, then four east and one north. `Vector(2, 3) + Vector(4, 1)` gives `Vector(x=6, y=4)`, its total movement from the start.

[Complete polymorphism and `__add__` example](solutions/question_08_polymorphism_operator_overloading.py)

### Question 9 Abstract classes

> What are abstract classes in Python? Explain the role of the ABC module and `@abstractmethod` decorator with an example.

An abstract class defines a common interface and possibly shared implementation, but it is not complete enough to instantiate directly. Inheriting from `ABC` activates Python's abstract-base-class mechanism. Decorating a method with `@abstractmethod` requires every concrete subclass to implement that operation. Attempting to instantiate an incomplete subclass raises `TypeError`.

```python
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """Return the shape area."""

class Circle(Shape):
    def area(self) -> float:
        return pi * self.radius ** 2
```

**Code walkthrough**

1. `class Shape(ABC)` creates the base class. The `@abstractmethod` line above `area()` makes that method a requirement for concrete shapes. Python raises `TypeError` if you try to create a `Shape()` directly.
2. `Circle` and `Rectangle` supply their own `area()` formulas. Both inherit `describe()`, which reads the class name with `type(self).__name__` and formats the result of `self.area()` to two decimal places.
3. The loop calls `describe()` for each object in the `shapes` list. The same formatting code prints `Circle area = 19.63` and `Rectangle area = 24.00` using the two formulas.

**Real-life example.** A landscaping app might show the area of a round flower bed and a rectangular lawn in the same report. Every bed type needs an area formula, and the shared reporting method can display the result for any type that provides one.

[Complete abstract `Shape` hierarchy](solutions/question_09_abstract_classes.py)

### Question 10 Exception handling blocks

> Explain exception handling in Python. Differentiate between `try`, `except`, `else`, and `finally` blocks.

Exception handling separates normal logic from error recovery. `try` contains code that might fail. One or more `except` blocks catch matching errors; specific exceptions should appear before broad ones. `else` runs only if the `try` block did not raise an exception, so it is useful for success-only processing. `finally` runs in both success and failure cases and is normally used for cleanup.

```python
try:
    result = float(first) / float(second)
except ValueError:
    print("Enter numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(result)
finally:
    print("Attempt finished")
```

**Code walkthrough**

1. `safe_divide()` takes two strings. Inside `try`, `float()` converts them into numbers and `/` divides them. An error jumps to the matching `except` block.
2. `safe_divide("10", "2")` reaches `else`, which prints and returns `5.0`. `safe_divide("10", "0")` reaches the `ZeroDivisionError` handler. `safe_divide("ten", "2")` reaches the `ValueError` handler. Both handlers return `None` to signal that no result is available.
3. `finally` prints the completion message after every attempt, even when a `return` has already been reached in another block.

**Real-life example.** A café splitting a ₹600 bill among three people can show ₹200 per person. If the guest count is zero or the cashier types `three`, the same flow gives a useful error and completes the attempt.

[Complete exception-handling demonstration](solutions/question_10_exception_handling.py)

[↑ Back to the solution index](#solution-index)

---

## Programming practice

### Question 11 Turtle graphics programming

> Write a Python program using the turtle module to draw a square, a triangle, a circle, and a star. Use different colors for each shape.

The answer separates reusable movement and polygon logic from the drawing sequence. A regular polygon turns by `360 / number_of_sides` after each edge. A five-point star turns 144 degrees after each edge. `penup()` and `pendown()` relocate the turtle without drawing unwanted connecting lines.

```python
pen.color("red")
for _ in range(5):
    pen.forward(150)
    pen.right(144)
```

**Code walkthrough**

1. `draw_shapes()` opens an 800 × 600 window. Before drawing each shape, `move_to()` lifts the pen, moves it to new coordinates with `goto(x, y)`, then lowers it so the next move draws a line.
2. `polygon()` repeats one forward step and one turn per side. For the blue square, `360 / 4` gives a 90-degree turn. For the green triangle, `360 / 3` gives 120 degrees.
3. `pen.circle(70)` draws a purple circle with radius 70. The red star uses five forward moves and 144-degree turns, which make its lines cross. The window waits in `mainloop()` when the drawing is done.

**Real-life example.** Imagine making a classroom flashcard with four colored shapes. Lifting and moving the pen between shapes keeps the card free of connecting lines, just as picking up a marker does on paper.

[Complete four-shape Turtle program](solutions/question_11_turtle_shapes.py)

### Question 12 Image manipulation

> Write a Python program using Pillow to open an image, display its dimensions, resize it to 300 x 300, rotate it by 90 degrees, convert it to grayscale, and save the processed image.

Pillow opens the file with a context manager so its file handle closes correctly. The image is converted to RGB for predictable input, resized to exactly 300 x 300, rotated, converted to grayscale mode `L`, and saved. `expand=True` is included so rotation does not clip the canvas; for a square image the dimensions remain 300 x 300.

```python
with Image.open(input_path) as source:
    print(source.size)
    image = source.convert("RGB").resize((300, 300))
    image = image.rotate(90, expand=True).convert("L")
    image.save(output_path)
```

**Code walkthrough**

1. `manipulate_image()` opens the input and prints its original `width` and `height` before applying any changes.
2. The same `image` variable is reassigned after each operation. `resize((300, 300))` makes a square and can stretch a rectangular photo. `rotate(90, expand=True)` turns that square 90 degrees counterclockwise. `convert("L")` turns the rotated result into grayscale.
3. `save(output_path)` writes a single image containing all three changes. If you give the script only an input path, its default output is `processed_q12.png`.

**Real-life example.** Given a sideways 640 × 480 photo, the script reports `640 x 480` first and writes a turned, grayscale 300 × 300 copy. Open both files to see how the changes build on one another.

[Complete image-manipulation program](solutions/question_12_image_manipulation.py)

### Question 13 Image cropping and enhancement

> Open an image, crop a selected region, increase brightness, increase contrast, apply a sharpening filter, and save the final image.

A crop box uses `(left, top, right, bottom)` pixel coordinates. If the user does not provide one, the program selects the centered half of the image. Pillow enhancement factors greater than 1 increase brightness or contrast. `UnsharpMask` sharpens edges with controlled radius, strength, and threshold and generally gives more control than a fixed sharpen kernel.

```python
image = image.crop(crop_box)
image = ImageEnhance.Brightness(image).enhance(1.25)
image = ImageEnhance.Contrast(image).enhance(1.35)
image = image.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
```

**Code walkthrough**

1. The optional `--crop` argument takes four integers in left, top, right, bottom order. If you skip it, the script uses the middle half of the width and height. For an 800 × 600 image, the default box is `(200, 150, 600, 450)`.
2. The script crops first. It passes that smaller image to `ImageEnhance.Brightness` with `1.25`, then passes the result to `ImageEnhance.Contrast` with `1.35`. In both operations, a factor of `1.0` would leave that property as it was.
3. `UnsharpMask` emphasizes edges so details can be easier to see. `radius` controls the area used around an edge, `percent` controls the strength, and `threshold` limits changes in areas with little tonal difference. The last line saves the enhanced result.

**Real-life example.** Suppose a photographed receipt is dark and surrounded by a tabletop. Use `--crop` to select just the receipt, then compare the saved image to see if the brighter paper and sharper edges make the text clearer.

[Complete crop and enhancement program](solutions/question_13_image_cropping_enhancement.py)

### Question 14 OOP programming with Student

> Create a `Student` class having `name`, `roll_no`, and `marks`. Add methods to display information, calculate percentage, and assign a grade. Create at least three objects and display their results.

The solution uses a dataclass to create the constructor and a readable representation automatically. Marks are stored as a list, allowing any number of equally weighted subjects. The percentage is the mean mark, and the grade method maps that percentage to explicit boundaries. Keeping the policy in one method makes it easy to change.

```python
@dataclass
class Student:
    name: str
    roll_no: str
    marks: list[float]

    def percentage(self):
        return sum(self.marks) / len(self.marks)
```

**Code walkthrough**

1. `@dataclass` creates the constructor from `name`, `roll_no`, and `marks`, so `Student(...)` can store those three values directly. Each object in the sample list has its own marks.
2. `percentage()` uses `sum(self.marks)` for the total and `len(self.marks)` for the number of subjects. Their quotient is the percentage when each subject is out of 100. The full script checks for an empty list and returns `0.0` to avoid dividing by zero.
3. `grade()` checks cutoffs from highest to lowest and returns at the first match. The final loop calls `display()` once per student to print name, roll number, marks, percentage, and grade.

**Real-life example.** A teacher entering Aarav's five marks of `91, 86, 94, 89, 92` gets a total of 452. The code divides by five to display `90.40%` and assigns `A+`.

[Complete class with three student objects](solutions/question_14_student_oop.py)

### Question 15 Inheritance programming with Employee

> Create a base class `Employee` containing employee name and salary. Create `Manager` and `Developer` derived classes, add one appropriate attribute to each, and implement a method to display employee details.

The base class owns the common `name`, `salary`, and formatting logic. `Manager` adds `team_size`, while `Developer` adds `programming_language`. Both override `details()` and use `super()` to reuse rather than duplicate the base output. A list typed as `Employee` demonstrates polymorphism because the correct overridden method is chosen for each object.

```python
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size
```

**Code walkthrough**

1. `Employee.__init__()` stores the name and salary, and `Employee.details()` formats those fields as a string.
2. `Manager` and `Developer` both call `super().__init__(name, salary)` to reuse that setup. Each then stores its own field. Their `details()` methods call `super().details()` to get the shared text and add role-specific information.
3. The final loop calls `employee.details()` on each object in the same list. Python chooses the manager or developer version according to the object it is given.

**Real-life example.** A company directory can show Meera's name and salary plus her team size of eight, and Rohan's name and salary plus his primary language, Python. Common fields are formatted in one place.

[Complete employee inheritance program](solutions/question_15_employee_inheritance.py)

### Question 16 Exception handling programming

> Accept two numbers and perform division. Handle division by zero, invalid input, and any other unexpected exception, and display appropriate messages.

User input begins as text, so conversion can raise `ValueError`. Division can raise `ZeroDivisionError`. Those predictable cases are handled specifically before a final `Exception` branch. The broad branch is a last resort and includes the exception type for diagnosis. The `else` block prints a result only when both conversion and division succeed, while `finally` confirms completion.

```python
try:
    result = float(input("Numerator: ")) / float(input("Denominator: "))
except ValueError:
    print("Invalid numeric input")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as error:
    print(f"Unexpected error: {error}")
```

**Code walkthrough**

1. `input()` waits for you to type a value and returns text. The program calls `float()` on each answer so values such as `2.5` can be used in division.
2. A value like `five` makes `float()` raise `ValueError`. A denominator of `0` raises `ZeroDivisionError`. The broader `except Exception as error` comes after the two specific handlers and can report unexpected failures such as an end-of-input error.
3. `else` prints `Result: ...` after a successful calculation. `finally` prints `Program finished.` for success and for handled errors. Run the script again to try another pair.

**Real-life example.** A driver enters `150` kilometres and `3` hours, and the program displays `Result: 50.0` for the average speed. If the driver enters `0` hours, the program prints `Cannot divide by zero.`

[Complete interactive division program](solutions/question_16_division_exception_handling.py)

### Question 17 Operator overloading with complex numbers

> Create a `ComplexNumber` class containing real and imaginary parts. Overload `+` so two objects can be added using `c3 = c1 + c2`.

Complex addition adds real parts together and imaginary parts together. `__add__` implements this rule and returns a new immutable object, leaving both operands unchanged. Returning `NotImplemented` for another type allows Python to handle the unsupported operation correctly. `__str__` provides conventional `a + bi` output.

```python
def __add__(self, other):
    if not isinstance(other, ComplexNumber):
        return NotImplemented
    return ComplexNumber(self.real + other.real,
                         self.imaginary + other.imaginary)
```

**Code walkthrough**

1. `ComplexNumber(4, 5)` stores `4` as `real` and `5` as `imaginary`. The dataclass has `frozen=True`, so its fields stay fixed once the object is created.
2. In `c3 = c1 + c2`, Python calls `c1.__add__(c2)`. The method confirms that `c2` is a `ComplexNumber` and then computes `4 + 2` for the real part and `5 + (-3)` for the imaginary part.
3. The method returns a new object with those parts. When it appears in the output, `__str__()` chooses the sign and uses `abs()` for the imaginary magnitude, so the result displays as `6 + 2i`.

**Real-life example.** Audio software uses complex numbers to represent components of a signal at a given frequency. If two signals contribute `4 + 5i` and `2 - 3i` at the same frequency, their combined contribution is `6 + 2i`.

[Complete complex-number class](solutions/question_17_complex_operator_overloading.py)

### Question 18 Multithreading programming

> Create two threads. Thread 1 prints numbers from 1 to 10, and Thread 2 prints their squares. Explain how the two threads execute concurrently.

Each `Thread` receives a target function. Calling `start()` schedules that function on a worker thread; it does not wait for the function to finish. Consequently, output may interleave as the scheduler switches between workers. Calling `join()` makes the main thread wait for completion. The short sleeps simulate I/O waiting and make concurrency visible. Threads are especially useful for I/O-bound tasks, not automatically for CPU-heavy Python loops.

```python
number_thread.start()
square_thread.start()
number_thread.join()
square_thread.join()
```

**Code walkthrough**

1. `print_numbers()` and `print_squares()` each loop through `range(1, 11)`, which includes 1 and stops before 11. The second function uses `number**2` to square the current number.
2. `Thread(target=print_numbers)` gives one worker its function to run. The other worker receives `print_squares`. Calling `start()` on both before joining either lets their work overlap. The short `sleep()` pauses give each worker a chance to run while the other waits.
3. Each `join()` waits for its worker to finish. You may see `Number thread: 3` near `Square thread: 3^2 = 9` in either order. `Both threads completed.` prints after both are done.

**Real-life example.** Two classroom helpers prepare paired study sheets. One reads out the numbers and the other reads out their squares. Their announcements can overlap in time, while the class starts the next exercise only after both helpers finish.

[Complete two-thread program](solutions/question_18_multithreading_numbers.py)

[↑ Back to the solution index](#solution-index)

---

## Datasets and application projects

### Question 19 Student performance dataset

> Create a CSV with at least 20 records containing Student ID, gender, age, department, attendance, assignment score, midterm score, final score, study hours, and result. Read it, identify missing values, calculate average marks, find the highest final score, calculate department averages, and identify attendance below 75%.

The answer generates exactly 20 deterministic records and adds two missing values so the missing-data check is meaningful. The CSV is read back with pandas. Per-student average marks are defined as the row-wise mean of assignment, midterm, and final scores; the overall average is then the mean of that calculated column. `idxmax()` locates the row with the best final score, `groupby()` calculates department results, and Boolean filtering selects attendance below 75.

```python
students["Average_Marks"] = students[
    ["Assignment_Score", "Midterm_Score", "Final_Score"]
].mean(axis=1)
highest = students.loc[students["Final_Score"].idxmax()]
department_means = students.groupby("Department")["Average_Marks"].mean()
low_attendance = students[students["Attendance"] < 75]
```

The script creates `student_performance.csv` in the current directory when run.

**Code walkthrough**

1. `create_dataset()` builds 20 dictionaries, one per student, and turns them into a pandas `DataFrame`, a table with named columns. Two fields are set to `None` so the CSV has blanks. `to_csv(..., index=False)` writes the table without adding pandas' row numbers as a column.
2. `pd.read_csv()` reads the saved file. `isna().sum()` counts blanks in each column. `mean(axis=1)` averages the three marks across each student's row. Calling `.mean()` on `Average_Marks` then averages the student results.
3. `idxmax()` finds the row label for the largest final score and `.loc[...]` retrieves that row. `groupby("Department")` gathers rows by department before averaging. The attendance filter selects known scores strictly below `75`.

**Real-life example.** A lecturer can use the attendance list to follow up with a student at 68%. A student at exactly 75% stays off that list, and a blank attendance entry appears in the missing-value count for the lecturer to investigate.

[Complete dataset generator and EDA](solutions/question_19_student_performance_eda.py)

### Question 20 Sales dataset preparation and EDA

> Create at least 30 retail records with product, category, price, quantity, discount, sales, region, and date. Determine the highest-sales product, highest-revenue category, highest-sales region, average price, missing or duplicate records, and low-sales products.

Sales is calculated consistently as `Price * Quantity * (1 - Discount)`. Because a product can appear in several transactions, product, category, and region totals are aggregated with `groupby().sum()` before ranking. Missing values and duplicates are counted explicitly. "Low sales" is ambiguous, so the answer defines it reproducibly as product totals at or below the first quartile.

```python
product_sales = sales.groupby("Product_Name")["Sales"].sum()
category_sales = sales.groupby("Category")["Sales"].sum()
region_sales = sales.groupby("Region")["Sales"].sum()
low_threshold = product_sales.quantile(0.25)
low_sales = product_sales[product_sales <= low_threshold]
```

**Code walkthrough**

1. `create_dataset()` loops 30 times to create sales records. `%` gives a remainder, which the program uses to cycle through the product and region lists. Each row calculates net sales by multiplying unit price by quantity, then multiplying by the fraction left after the discount.
2. `analyze()` reads the CSV. The three `groupby(...)["Sales"].sum()` calls add sales by product, category, or region. `sort_values(ascending=False)` puts the largest total first. The price mean uses one price per transaction row, and `duplicated().sum()` counts repeated rows.
3. `.quantile(0.25)` finds the first-quartile cutoff among the product totals. The `<=` filter lists every product whose total is at or below that cutoff.

**Real-life example.** A shop sells two ₹2,500 pairs of headphones at a 10% discount. The row contributes `2500 × 2 × 0.90 = ₹4,500` to the headphones, Electronics, and the sale's region totals. A second headphone sale adds to the same product total.

[Complete 30-record sales generator and EDA](solutions/question_20_sales_eda.py)

### Question 21 Weather dataset EDA

> Prepare at least 30 days of date, temperature, humidity, rainfall, wind speed, and weather condition. Calculate temperature statistics, the maximum-rainfall day, the temperature-humidity relationship, the most common condition, and possible temperature outliers.

The solution creates 30 dated records and calculates mean, median, minimum, and maximum temperature. `idxmax()` locates the wettest day. Pearson correlation summarizes the direction and strength of the linear temperature-humidity relationship: values near -1 are strongly negative, values near +1 strongly positive, and values near 0 indicate little linear relationship. `mode()` finds the most frequent condition.

Possible temperature outliers use the interquartile-range rule. If `IQR = Q3 - Q1`, candidates lie below `Q1 - 1.5 * IQR` or above `Q3 + 1.5 * IQR`. The generated data contains one unusual hot day so the detector can demonstrate its output.

```python
correlation = weather["Temperature"].corr(weather["Humidity"])
q1, q3 = weather["Temperature"].quantile([0.25, 0.75])
iqr = q3 - q1
outliers = weather[(weather["Temperature"] < q1 - 1.5 * iqr) |
                   (weather["Temperature"] > q3 + 1.5 * iqr)]
```

**Code walkthrough**

1. `create_dataset()` adds one `timedelta` per day to the start date to make 30 daily records. It deliberately inserts a `44.0` temperature to give the outlier check something to find.
2. `analyze()` reads the dates as dates and reports the temperature mean, median, minimum, and maximum. `idxmax()` and `.loc` look up the wettest day's entire row. `.mode()` finds the most common weather condition, and `.corr()` measures how temperature and humidity move together in these sample rows.
3. The difference between the 75th and 25th percentiles is the interquartile range. The script uses that range to set lower and upper limits. `|` combines the two comparisons so a row is picked if it falls below the lower limit or above the upper limit.

**Real-life example.** A school weather club sees a 44 °C reading among days in the high twenties and low thirties. The script flags it for review. Students can compare it with their handwritten log to see whether it was a genuine hot day or a typing error.

[Complete weather generator and EDA](solutions/question_21_weather_eda.py)

### Question 22 Image dataset scenario

> Explain how to prepare healthy and diseased plant-leaf images, including resizing, format checking, RGB or grayscale conversion, normalization, organization, duplicate detection, train-validation-test splitting, and augmentation.

The source should have reliable labels, such as `healthy/` and `diseased/` folders. Every file must be decoded, not merely checked by extension, because a file can have a valid name but corrupt content. Images are converted to a consistent mode and aspect-ratio-preserving size. The answer hashes normalized pixel bytes with SHA-256 to remove exact content duplicates even when filenames differ.

The example creates 70% training, 15% validation, and 15% test partitions with a fixed random seed. Augmentation is applied only to training data, because augmenting validation or test sets changes the evaluation distribution. Pixel values are demonstrated as `float32 / 255.0`, producing the usual `[0, 1]` model input range. In real research, all images of the same physical plant must remain in one partition to avoid leakage.

```python
image = ImageOps.fit(source.convert("RGB"), (224, 224))
digest = hashlib.sha256(image.tobytes()).hexdigest()
normalized = np.asarray(image, dtype=np.float32) / 255.0
```

**Code walkthrough**

1. `prepare_dataset()` takes the label from the first folder under the input root and looks for supported filename extensions. `normalized_image()` opens each candidate, calls `load()` to read the pixels, converts to RGB, and uses `ImageOps.fit()` to crop and resize it to 224 × 224.
2. `pixel_hash()` turns the prepared pixel bytes into a fingerprint. The `seen_hashes` set remembers fingerprints already encountered. A repeat is skipped before splitting, so copies with the same prepared pixels cannot enter multiple splits through that loop.
3. A fixed seed makes the shuffled order repeatable. The script saves the split images as JPEGs and creates a flipped JPEG for each training image. It divides one sample array by `255.0` to demonstrate normalization. The saved JPEGs still contain regular image pixels.

**Real-life example.** A gardening club collects `healthy/` and `diseased/` leaf photos. Two members submit identical copies of one photo under different names. The fingerprint check keeps one copy, and a training image can get a mirrored version while validation and test files stay as saved.

[Complete preparation pipeline](solutions/question_22_plant_image_dataset_preparation.py)

### Question 23 EDA for an employee dataset

> Given Employee ID, age, gender, department, salary, experience, performance score, and working hours, calculate average salary, the department with the highest average salary, average experience, missing values, the employee with the highest performance score, and the experience-salary relationship.

The program can analyze an existing CSV or generate a reproducible example. Numeric means answer the salary and experience questions. Department means are sorted to identify the highest. `isna().sum()` reports missing cells per field, while `idxmax()` returns the complete row for the highest performance score. Pearson correlation measures the linear association between experience and salary; it does not by itself prove that experience causes a salary change.

```python
department_salary = employees.groupby("Department")["Salary"].mean()
top = employees.loc[employees["Performance_Score"].idxmax()]
correlation = employees["Experience"].corr(employees["Salary"])
```

**Code walkthrough**

1. By default, `create_example()` writes a sample table of 16 employees. To preserve and read your own input file, pass `--use-existing --csv employee_records.csv` to skip generation.
2. `analyze()` uses `.mean()` on the `Salary` and `Experience` columns. `groupby("Department")["Salary"].mean()` creates one average salary per department. Sorting the result puts the highest first.
3. `isna().sum()` counts empty cells by column. `idxmax()` selects the first employee row with the highest performance score if there is a tie. `.corr()` compares experience and salary across employees.

**Real-life example.** An HR assistant comparing two departments can use this report to see that salaries of ₹40,000 and ₹60,000 in one department average ₹50,000. A blank `Working_Hours` entry can appear in the missing-data count while that employee's salary still contributes to the average.

[Complete employee EDA program](solutions/question_23_employee_eda.py)

### Question 24 Image classification scenario

> A hospital wants to classify X-ray images. Explain a complete Python preprocessing pipeline including loading, resizing, normalization, grayscale or RGB conversion, splitting, augmentation, and corrupted-image handling.

The pipeline discovers supported files under class folders, fully decodes them inside `try` blocks, converts to a consistent color mode, pads to 224 x 224 without distorting aspect ratio, and normalizes pixel values to `[0, 1]`. Invalid images are recorded in a separate manifest rather than silently disappearing. Train, validation, and test CSV manifests make the split explicit and repeatable.

For medical data, splitting must occur by patient ID, not independently by image, because images from one patient in both training and test sets cause leakage. Augmentation must be clinically appropriate and training-only. The system should also remove protected metadata, validate labels, log transformations, and undergo clinical/privacy review; this educational example is not a diagnostic system.

```python
with Image.open(path) as source:
    source.load()
    image = ImageOps.pad(source.convert("L"), (224, 224), color=0)
    array = np.asarray(image, dtype=np.float32) / 255.0
```

**Code walkthrough**

1. `preprocess()` opens an image, reads its pixels, and uses `"L"` for one grayscale channel. `ImageOps.pad()` scales the image to fit a 224 × 224 square and fills the remaining space with black. NumPy turns the pixels into a number grid, and dividing by `255.0` puts values between 0 and 1.
2. `build_manifests()` checks the resulting grid shape and puts each successful path and folder label in `valid`. A file that raises a handled error goes into the corruption report with its error message.
3. The script shuffles valid paths with a fixed seed, slices them into three groups, and writes one CSV list per group. Those CSVs point to the source files. A training loader can call `preprocess()` again and apply training-only augmentation.

**Real-life example.** In a class exercise using synthetic X-ray-like images, a 400 × 200 image fits inside the square with black space above and below. An unreadable `broken.png` appears in `corrupted.csv`, so it can be investigated before training.

[Complete X-ray preprocessing and manifest builder](solutions/question_24_xray_preprocessing_pipeline.py)

### Question 25 GUI based Student Management System

> Design a GUI that accepts student name, roll number, and marks; calculates percentage; displays grade; and clears the fields. Explain the GUI library and major components.

The answer uses Tkinter because it is Python's standard cross-platform GUI toolkit. The root `Tk` object is the application window. `ttk.Label` and `ttk.Entry` display prompts and accept input. `StringVar` connects widget values to program state. `ttk.Button` binds user actions to `calculate()` and `clear()` callbacks, and `grid()` arranges the interface.

The calculation callback checks for missing identity fields, validates that every mark is numeric and between 0 and 100, calculates the arithmetic mean, and maps the result to a grade. Errors use message boxes instead of terminating the application.

```python
ttk.Button(frame, text="Calculate", command=self.calculate)
ttk.Button(frame, text="Clear", command=self.clear)
window.mainloop()
```

**Code walkthrough**

1. `tk.Tk()` opens the window. The app creates five mark inputs and uses `StringVar` objects to connect the entries and result labels to program values. `grid()` places the widgets in numbered rows and columns.
2. `command=self.calculate` gives the Calculate button a function to call later, when clicked. `calculate()` checks name and roll number first, converts the five mark strings with `float()`, and shows an error for nonnumeric marks or marks outside 0 to 100.
3. On success, the method averages the marks and uses `.set()` to update the percentage and grade shown in the window. The Clear button calls `clear()` to empty the inputs and reset the two result labels to dashes.

**Real-life example.** A teacher enters roll number `S001` and marks `80, 85, 90, 75, 70`. Clicking Calculate shows `80.00%` and `A`. Clicking Clear prepares the form for the next student.

[Complete Tkinter Student Management System](solutions/question_25_student_management_gui.py)

### Question 26 Client server programming

> A client sends a student's roll number to a server, and the server returns the result. Write basic Python client and server programs using `socket` and explain the communication process.

The server creates a TCP socket, binds it to an address, begins listening, and accepts connections. A client creates its own TCP socket and connects to the same host and port. It encodes the roll number to bytes and sends it. The server decodes the request, looks up the result, encodes the response, and sends it back. Context managers close sockets even when an error occurs.

One file provides both programs through a mode argument. Start these in separate terminals:

```bash
python solutions/question_26_client_server.py server
python solutions/question_26_client_server.py client --roll S001
```

The example binds to `127.0.0.1`, so it accepts local-machine connections only. A production version would need authentication, a structured protocol, request-size limits, timeouts, encryption, logging, and controlled exposure.

**Code walkthrough**

1. In `server` mode, `bind()` sets the address and port, `listen()` prepares the socket for connections, and `accept()` waits for one. The default address and port are `127.0.0.1` and `5000`.
2. In `client` mode, `connect()` opens that connection. `encode("utf-8")` turns the roll number string into bytes for `sendall()`. The server reads the short request with `recv()`, decodes the bytes into text, removes surrounding spaces, and converts letters to uppercase.
3. `RESULTS.get()` looks up the roll number and supplies `Result not found` for an unknown key. The server sends the chosen text as bytes and the client decodes and prints it. After serving that client, the server loops back to wait for another connection.

**Real-life example.** Think of a student asking the results desk for roll number `S001`. In the example, a client sends that number and the server replies `Pass - 82%`. Try `S999` to see the reply for an unknown roll number.

[Complete TCP client and server](solutions/question_26_client_server.py)

### Question 27 Multithreading scenario

> Explain why multithreading can help a web application receiving 10 simultaneous requests. Create five threads that print when each user request starts and completes.

Web requests often wait for databases, files, APIs, or networks. A thread handling one waiting request does not have to prevent other threads from progressing, so threading can improve throughput and responsiveness for I/O-bound work. It does not guarantee faster CPU-heavy Python execution because of the Global Interpreter Lock; process pools, asynchronous I/O, or a production application server may be more suitable depending on the workload.

The answer creates five workers, starts all of them, and then joins all of them. The printed order can vary, demonstrating that scheduling is concurrent.

```python
threads = [Thread(target=process_request, args=(request_id,))
           for request_id in range(1, 6)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
```

**Code walkthrough**

1. The list comprehension builds five `Thread` objects, with IDs 1 through 5. Each gets `process_request` as its target and `args=(request_id,)` as its arguments. The comma makes a one-item tuple.
2. `process_request()` prints a start message, waits briefly with `time.sleep()`, and prints a completion message. The wait represents the time a request might spend waiting for another service.
3. The first loop starts every thread. The second waits for each with `join()`. Several start messages can appear before the first completion message, because the requests can wait at the same time.

**Real-life example.** Five students look up book availability on a library website. While the first lookup waits for the catalog database, the server can start the other lookups. The printed request IDs let you follow each lookup's start and finish separately.

[Complete five-request simulation](solutions/question_27_multithreading_user_requests.py)

### Question 28 Robust image processing system

> Process hundreds of images from a folder: ignore unsupported formats, detect corruption, resize valid images to 224 x 224, convert to RGB, save to another directory, count successes and failures, and use exception handling.

The program recursively scans the input directory and filters extensions before opening files. Each supported file is fully decoded using `load()`, converted to RGB, and resized with `ImageOps.fit`, which fills the requested size without stretching the image. Its relative folder path is preserved in the output. Errors are caught per image, allowing the batch to continue, and final counters report both outcomes.

```python
try:
    with Image.open(path) as source:
        source.load()
        image = ImageOps.fit(source.convert("RGB"), (224, 224))
        image.save(destination, "JPEG")
    successful += 1
except (OSError, ValueError, UnidentifiedImageError):
    failed += 1
```

**Code walkthrough**

1. `rglob("*")` searches the input folder and its subfolders. The first `if` uses `continue` to skip directories and files whose lowercase extension is outside the supported set.
2. Inside `try`, `source.load()` reads the pixels so Pillow can detect many damaged files. `ImageOps.fit()` fills a 224 × 224 image while preserving proportions by cropping where needed. `relative_to()` keeps the original subfolder layout, and `with_suffix(".jpg")` gives the saved file a JPEG name.
3. A successful save increments `successful`. An error the script handles increments `failed`, prints the file name and error, and lets the loop continue. Unsupported files are skipped before either counter changes.

**Real-life example.** Suppose a shop's photo folder contains valid files `shoe.png` and `shirt.jpg`, a broken `bag.png`, and `notes.txt`. The run saves `shoe.jpg` and `shirt.jpg`, reports two successes and one failure, and skips the notes file.

[Complete robust folder processor](solutions/question_28_robust_image_processor.py)

### Question 29 Customer purchasing behavior EDA

> Prepare at least 50 customer records with demographic, purchase, order, rating, payment, and satisfaction fields. Display information, check missing values and duplicates, calculate descriptive statistics, find popular category and highest-average city, calculate average rating, identify high-value customers, find correlations, and create at least three plots.

The script creates 50 deterministic records and one missing rating, then prints `info()`, missing counts, duplicates, and descriptive statistics. The most popular category uses `mode()`, while grouped city averages identify the highest. High-value customers are explicitly defined as those at or above the 75th percentile of purchase amount. Correlation is calculated only for numeric columns and is interpreted as association rather than causation.

Three saved plots answer complementary questions: total purchase amount by product category, average purchase amount by city, and a numerical correlation heatmap. The non-interactive Matplotlib backend lets the script create images without opening windows.

```python
threshold = customers["Purchase_Amount"].quantile(0.75)
high_value = customers[customers["Purchase_Amount"] >= threshold]
correlations = customers.select_dtypes(include="number").corr()
```

**Code walkthrough**

1. `create_dataset()` builds 50 example customer rows and leaves one rating blank. `info()` shows column types and nonblank counts, while `describe(include="all")` summarizes both numeric columns and text fields. `isna()` and `duplicated()` help check data quality.
2. `.mode()` finds the category that occurs most often. `groupby("City")["Purchase_Amount"].mean()` works out the average purchase per city, and `.quantile(0.75)` sets the cutoff for high-value purchases. `select_dtypes(include="number")` picks the columns that can be compared with `.corr()`.
3. Matplotlib saves two horizontal bar charts and a heatmap. The bars compare category totals and city averages. Each heatmap cell colors the correlation for one pair of numeric columns.

**Real-life example.** An online shop can open the city chart to compare typical basket sizes. If its 75th-percentile cutoff were ₹20,000, a ₹22,000 purchase would qualify as high-value. A product category can be most frequent even if another category brings in more revenue.

[Complete 50-record EDA and plotting program](solutions/question_29_customer_purchase_eda.py)

### Question 30 Python based Image Dataset Management System

> Design a system that reads multiple image folders; records image name, class, dimensions, format, and file size; detects corruption; preprocesses images; writes CSV; performs EDA; uses multithreading; provides a folder-selection GUI; and displays totals for images, classes, formats, and corrupted files. Explain the architecture and Python concepts or modules used at each stage.

The solution uses four logical layers. The **presentation layer** is a Tkinter interface for source/output selection, starting work, status updates, and a final summary. The **application layer** is `ImageDatasetManager`, which coordinates the workflow independently of the GUI. The **worker layer** uses `ThreadPoolExecutor` so multiple independent image files can be read and processed concurrently. The **data layer** uses `pathlib` for discovery, Pillow for validation and preprocessing, a dataclass for each metadata record, and pandas for CSV export and EDA summaries.

Each worker fully decodes one file, extracts original metadata, converts a valid image to RGB, resizes it to 224 x 224, and writes it under `processed/` while preserving relative folders. It returns an `ImageRecord` whether it succeeds or fails. Because a failure becomes data rather than an uncaught exception, one corrupt image cannot stop the batch. The CSV contains both valid and corrupt records, which preserves auditability.

The code demonstrates classes, objects, encapsulation, dataclasses, exception handling, file handling, image processing, multithreading, GUI event handling, callbacks, DataFrames, and EDA. The GUI launches processing on a background thread so its event loop remains responsive; worker threads perform the per-image tasks.

```python
with ThreadPoolExecutor(max_workers=self.workers) as executor:
    futures = [executor.submit(self.process_one, path) for path in paths]
    records = [future.result() for future in as_completed(futures)]

frame = pd.DataFrame(asdict(record) for record in records)
frame.to_csv(output_root / "image_dataset.csv", index=False)
```

Run without arguments to open the GUI, or run headlessly:

```bash
python solutions/question_30_image_dataset_management_system.py
python solutions/question_30_image_dataset_management_system.py --source images --output results
```

**Code walkthrough**

1. The entry point reads `--source` and `--output`. With both supplied, it runs the manager directly. Without either, Tkinter opens a form. When you click Build Dataset, the app starts a background thread so the window can continue responding while the manager works.
2. `discover()` finds supported files and `class_for()` reads each label from its first subfolder. `executor.submit()` gives `process_one()` a file and returns a `Future`, an object holding a result that will arrive later. `as_completed()` lets the manager collect files as their workers finish.
3. `process_one()` saves a standardized copy when it succeeds and returns an `ImageRecord` with the original dimensions and format. For a handled processing error, it returns a record with the error message. `asdict()` turns each record into a dictionary so pandas can write one CSV row per file. The manager counts classes, decoded formats, and errors, then reports the summary.

**Real-life example.** A wildlife club selects a folder containing `birds/` and `mammals/`. If workers find one valid JPEG, one valid PNG, and one broken image across the two folders, the CSV has three rows. The GUI reports three images, two classes, the two formats read successfully, and one corrupted file.

[Complete architecture and working prototype](solutions/question_30_image_dataset_management_system.py)

[↑ Back to the solution index](#solution-index)

---

## Working with data and images

- **Example datasets.** Questions 19, 20, 21, 23, and 29 generate CSVs when you run them. Question 29 also saves three plots.
- **Image inputs.** For programs that process files or directories, use your own source images and choose a separate output path. Run the program with `--help` to see its arguments.

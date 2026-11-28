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

[Complete pixel and channel demonstration](solutions/question_02_digital_images.py)

### Question 3 Common image formats

> Explain the different common image formats such as JPEG, PNG, BMP, and GIF. Compare them based on compression, quality, and suitable applications.

- **JPEG** uses lossy compression. It creates small files and is well suited to photographs, but high compression introduces artifacts. It does not support an alpha transparency channel.
- **PNG** uses lossless compression and supports alpha transparency. It preserves text and edges, which makes it suitable for screenshots, diagrams, logos, and intermediate editing files.
- **BMP** commonly stores pixels without effective compression. It is simple and exact but usually much larger than JPEG or PNG, so it is uncommon for web delivery.
- **GIF** stores palette images with at most 256 colors per frame. It supports animation and simple transparency, making it useful for short animations and simple graphics rather than detailed photographs.

The program stores the comparison as structured dictionaries and prints compression, quality, special capabilities, and suitable uses for each format.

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

[Complete preparation pipeline](solutions/question_22_plant_image_dataset_preparation.py)

### Question 23 EDA for an employee dataset

> Given Employee ID, age, gender, department, salary, experience, performance score, and working hours, calculate average salary, the department with the highest average salary, average experience, missing values, the employee with the highest performance score, and the experience-salary relationship.

The program can analyze an existing CSV or generate a reproducible example. Numeric means answer the salary and experience questions. Department means are sorted to identify the highest. `isna().sum()` reports missing cells per field, while `idxmax()` returns the complete row for the highest performance score. Pearson correlation measures the linear association between experience and salary; it does not by itself prove that experience causes a salary change.

```python
department_salary = employees.groupby("Department")["Salary"].mean()
top = employees.loc[employees["Performance_Score"].idxmax()]
correlation = employees["Experience"].corr(employees["Salary"])
```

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

[Complete architecture and working prototype](solutions/question_30_image_dataset_management_system.py)

[↑ Back to the solution index](#solution-index)

---

## Working with data and images

- **Example datasets.** Questions 19, 20, 21, 23, and 29 generate CSVs when you run them. Question 29 also saves three plots.
- **Image inputs.** For programs that process files or directories, use your own source images and choose a separate output path. Run the program with `--help` to see its arguments.

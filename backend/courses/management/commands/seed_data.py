from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from courses.models import (
    Course, Module, Lesson, CodeExample, CommonMistake,
    Exercise, Quiz, Question, Answer, Resource,
    MiniProject, GuidedProject, ProjectStep
)
from progress.models import Achievement

User = get_user_model()


class Command(BaseCommand):
    help = 'Seeds the database with C# course content'

    def handle(self, *args, **options):
        self.stdout.write('Seeding C# Pro learning platform...')

        # Create demo user
        if not User.objects.filter(username='demouser').exists():
            User.objects.create_user('demouser', 'demo@example.com', 'demopass123')

        self._create_achievements()
        self._create_fundamentals_course()
        self._create_intermediate_course()
        self._create_advanced_course()
        self._create_desktop_course()
        self._create_libraries_course()
        self._create_projects()

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))

    def _create_achievements(self):
        achievements = [
            {'title': 'First Steps', 'slug': 'first-steps', 'description': 'Complete your first lesson', 'icon': '👣', 'xp_reward': 10, 'criteria': {'lessons_completed': 1}},
            {'title': 'Quick Learner', 'slug': 'quick-learner', 'description': 'Complete 10 lessons', 'icon': '📚', 'xp_reward': 50, 'criteria': {'lessons_completed': 10}},
            {'title': 'Dedicated Student', 'slug': 'dedicated-student', 'description': 'Complete 25 lessons', 'icon': '🎓', 'xp_reward': 100, 'criteria': {'lessons_completed': 25}},
            {'title': 'Quiz Master', 'slug': 'quiz-master', 'description': 'Pass 5 quizzes', 'icon': '🧠', 'xp_reward': 75, 'criteria': {'quizzes_passed': 5}},
            {'title': 'Perfect Score', 'slug': 'perfect-score', 'description': 'Get 100% on any quiz', 'icon': '💯', 'xp_reward': 100, 'criteria': {'perfect_quiz': True}},
            {'title': 'Project Builder', 'slug': 'project-builder', 'description': 'Complete your first project', 'icon': '🏗️', 'xp_reward': 100, 'criteria': {'projects_completed': 1}},
            {'title': 'Code Warrior', 'slug': 'code-warrior', 'description': 'Complete 10 exercises', 'icon': '⚔️', 'xp_reward': 75, 'criteria': {'exercises_completed': 10}},
            {'title': 'Streak Master', 'slug': 'streak-master', 'description': 'Maintain a 7-day streak', 'icon': '🔥', 'xp_reward': 150, 'criteria': {'streak_days': 7}},
            {'title': 'C# Novice', 'slug': 'csharp-novice', 'description': 'Complete the C# Fundamentals course', 'icon': '🌱', 'xp_reward': 200, 'criteria': {'course_completed': 'csharp-fundamentals'}},
            {'title': 'OOP Expert', 'slug': 'oop-expert', 'description': 'Complete the Intermediate C# course', 'icon': '🏛️', 'xp_reward': 300, 'criteria': {'course_completed': 'intermediate-csharp'}},
        ]
        for ach in achievements:
            Achievement.objects.get_or_create(slug=ach['slug'], defaults=ach)

    def _create_fundamentals_course(self):
        course, _ = Course.objects.get_or_create(
            slug='csharp-fundamentals',
            defaults={
                'title': 'C# Fundamentals',
                'short_description': 'Master the basics of C# programming - variables, data types, control flow, and object-oriented basics.',
                'description': 'This comprehensive course covers everything you need to start your C# journey. From setting up your development environment to writing your first classes, you will build a solid foundation in C# programming.',
                'icon': '📘',
                'difficulty': 'beginner',
                'order': 1,
                'estimated_hours': 15,
                'is_published': True,
            }
        )

        modules_data = [
            {
                'title': 'Getting Started with C#',
                'slug': 'getting-started',
                'description': 'Set up your environment and write your first C# program',
                'order': 1,
                'estimated_minutes': 45,
                'lessons': [
                    {
                        'title': 'What is C#?',
                        'slug': 'what-is-csharp',
                        'order': 1,
                        'estimated_minutes': 10,
                        'xp_reward': 10,
                        'content': '''
<h2>What is C#?</h2>
<p>C# (pronounced "C Sharp") is a modern, object-oriented programming language developed by Microsoft. It is part of the .NET ecosystem and is used to build a wide variety of applications.</p>

<h3>A Brief History</h3>
<p>C# was created by Anders Hejlsberg at Microsoft in 2000. It was designed to combine the power of C++ with the simplicity of Visual Basic. Since then, it has evolved through many versions, with C# 12 being the latest major release.</p>

<h3>What Can You Build with C#?</h3>
<ul>
<li><strong>Desktop Applications:</strong> Windows Forms, WPF, WinUI 3, Avalonia, MAUI</li>
<li><strong>Web Applications:</strong> ASP.NET Core, Blazor</li>
<li><strong>Games:</strong> Unity game engine uses C# as its primary language</li>
<li><strong>Mobile Apps:</strong> Xamarin, .NET MAUI</li>
<li><strong>Cloud Services:</strong> Azure Functions, microservices</li>
<li><strong>IoT:</strong> Internet of Things applications</li>
</ul>

<h3>Why Learn C#?</h3>
<ul>
<li><strong>Industry Demand:</strong> C# is consistently one of the most sought-after programming languages</li>
<li><strong>Cross-Platform:</strong> .NET Core/.NET 6+ runs on Windows, macOS, and Linux</li>
<li><strong>Great Tooling:</strong> Visual Studio is one of the best IDEs available</li>
<li><strong>Strong Typing:</strong> Catch errors at compile-time rather than runtime</li>
<li><strong>Rich Ecosystem:</strong> NuGet package manager with hundreds of thousands of packages</li>
</ul>
                        ''',
                        'content_diagram': 'graph TD\n    A[C# Language] --> B[Desktop Apps]\n    A --> C[Web Apps]\n    A --> D[Games]\n    A --> E[Mobile]\n    A --> F[Cloud]\n    A --> G[IoT]\n    B --> B1[WPF]\n    B --> B2[WinUI 3]\n    B --> B3[Avalonia]\n    C --> C1[ASP.NET]\n    C --> C2[Blazor]\n    D --> D1[Unity]\n    E --> E1[MAUI]',
                    },
                    {
                        'title': 'Setting Up Your Development Environment',
                        'slug': 'setup-environment',
                        'order': 2,
                        'estimated_minutes': 15,
                        'xp_reward': 10,
                        'content': '''
<h2>Setting Up Your Development Environment</h2>
<p>To write and run C# code, you need two things: the .NET SDK and a code editor.</p>

<h3>Option 1: Visual Studio (Recommended for Desktop Development)</h3>
<p>Visual Studio is the premier IDE for C# development. It includes everything you need built in.</p>
<ol>
<li>Download Visual Studio Community (free) from visualstudio.microsoft.com</li>
<li>Run the installer and select ".NET desktop development" workload</li>
<li>Launch Visual Studio and create a new Console App project</li>
</ol>

<h3>Option 2: VS Code (Lightweight Alternative)</h3>
<p>VS Code is a free, cross-platform code editor.</p>
<ol>
<li>Download VS Code from code.visualstudio.com</li>
<li>Install the C# extension (by Microsoft)</li>
<li>Install the .NET SDK from dotnet.microsoft.com</li>
<li>Open a terminal and run: dotnet new console -n MyFirstApp</li>
<li>Open the folder in VS Code</li>
</ol>

<h3>Your First Program</h3>
<p>Every C# program starts in a <code>Main</code> method. Here is the classic "Hello, World!" program:</p>
                        ''',
                        'is_free': True,
                    },
                ],
                'code_examples': [
                    {
                        'title': 'Hello World Program',
                        'code': 'using System;\n\nclass Program\n{\n    static void Main(string[] args)\n    {\n        Console.WriteLine("Hello, World!");\n        Console.WriteLine("Welcome to C#!");\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'This program prints "Hello, World!" to the console. The using statement imports the System namespace. The Program class contains the Main method, which is the entry point of every C# application.',
                        'output': 'Hello, World!\nWelcome to C#!',
                    },
                    {
                        'title': 'Interactive Input Example',
                        'code': 'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.Write("What is your name? ");\n        string name = Console.ReadLine();\n        Console.WriteLine($"Hello, {name}! Nice to meet you.");\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'This program asks for user input using Console.ReadLine() and uses string interpolation ($) to create a personalized greeting.',
                        'output': 'What is your name? Alice\nHello, Alice! Nice to meet you.',
                    },
                ],
                'common_mistakes': [
                    {
                        'mistake': 'Forgetting the semicolon at the end of statements',
                        'explanation': 'In C#, every statement must end with a semicolon (;). This is one of the most common errors beginners make.',
                        'correct_code': 'Console.WriteLine("Hello"); // <-- semicolon required',
                    },
                    {
                        'mistake': 'Using Console.WriteLine without the using System; directive',
                        'explanation': 'The Console class lives in the System namespace. Without "using System;" at the top, you need to write System.Console.WriteLine().',
                        'correct_code': 'using System;\n\nclass Program {\n    static void Main() {\n        Console.WriteLine("Hello");\n    }\n}',
                    },
                ],
                'exercises': [
                    {
                        'title': 'Personalized Greeting',
                        'description': 'Write a program that asks for the user\'s name and age, then prints a message saying "Hello [name], you are [age] years old!"',
                        'starter_code': 'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        // Your code here\n        \n    }\n}',
                        'solution_code': 'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.Write("Enter your name: ");\n        string name = Console.ReadLine();\n        \n        Console.Write("Enter your age: ");\n        int age = int.Parse(Console.ReadLine());\n        \n        Console.WriteLine($"Hello {name}, you are {age} years old!");\n    }\n}',
                        'hint': 'Use Console.ReadLine() for input and Console.WriteLine() for output. Remember to convert the age input using int.Parse().',
                        'difficulty': 'easy',
                    },
                ],
            },
            {
                'title': 'Variables and Data Types',
                'slug': 'variables-data-types',
                'description': 'Learn about variables, data types, and type conversion in C#',
                'order': 2,
                'estimated_minutes': 60,
                'lessons': [
                    {
                        'title': 'Understanding Variables',
                        'slug': 'understanding-variables',
                        'order': 1,
                        'estimated_minutes': 15,
                        'xp_reward': 10,
                        'content': '''
<h2>Understanding Variables</h2>
<p>A variable is a container that stores a value in memory. Think of it like a labeled box where you can put data and retrieve it later.</p>

<h3>Declaring Variables</h3>
<p>In C#, you must declare the type of a variable before using it:</p>

<h3>Variable Naming Rules</h3>
<ul>
<li>Names must start with a letter or underscore</li>
<li>Names can contain letters, digits, and underscores</li>
<li>Names are case-sensitive (myVar and MyVar are different)</li>
<li>Use camelCase for local variables (e.g., myVariable)</li>
<li>Use meaningful names that describe the purpose</li>
</ul>

<h3>Type Inference with var</h3>
<p>C# can infer the type of a variable using the var keyword:</p>
                        ''',
                        'content_diagram': 'flowchart LR\n    A[Variable Name] --> B[Memory Location]\n    B --> C[Value]\n    D[Data Type] --> B\n    style A fill:#4ade80\n    style D fill:#60a5fa',
                    },
                    {
                        'title': 'Common Data Types',
                        'slug': 'common-data-types',
                        'order': 2,
                        'estimated_minutes': 20,
                        'xp_reward': 10,
                        'content': '''
<h2>Common Data Types in C#</h2>
<p>C# is a strongly-typed language. Every variable has a specific type that determines what kind of data it can store and what operations can be performed on it.</p>

<h3>Numeric Types</h3>
<table>
<tr><th>Type</th><th>Size</th><th>Range</th><th>Usage</th></tr>
<tr><td>int</td><td>32-bit</td><td>-2.1B to 2.1B</td><td>Whole numbers</td></tr>
<tr><td>long</td><td>64-bit</td><td>Very large</td><td>Large whole numbers</td></tr>
<tr><td>float</td><td>32-bit</td><td>~7 digits precision</td><td>Decimal numbers</td></tr>
<tr><td>double</td><td>64-bit</td><td>~15 digits precision</td><td>High precision decimals</td></tr>
<tr><td>decimal</td><td>128-bit</td><td>~28 digits precision</td><td>Financial calculations</td></tr>
</table>

<h3>Text Types</h3>
<ul>
<li><strong>char:</strong> A single character (e.g., 'a', 'Z', '9')</li>
<li><strong>string:</strong> A sequence of characters (e.g., "Hello World")</li>
</ul>

<h3>Boolean Type</h3>
<ul>
<li><strong>bool:</strong> Can be either true or false</li>
</ul>

<h3>Special Types</h3>
<ul>
<li><strong>object:</strong> The base type for all types</li>
<li><strong>dynamic:</strong> Bypasses compile-time type checking</li>
<li><strong>var:</strong> Implicitly typed local variable</li>
</ul>
                        ''',
                        'content_diagram': 'graph TD\n    A[C# Data Types] --> B[Value Types]\n    A --> C[Reference Types]\n    B --> D[int]\n    B --> E[double]\n    B --> F[bool]\n    B --> G[char]\n    B --> H[decimal]\n    C --> I[string]\n    C --> J[class]\n    C --> K[interface]',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'Variables in Action',
                        'code': '// Numeric types\nint age = 25;\nlong population = 8_000_000_000;\ndouble price = 19.99;\nfloat temperature = 23.5f;\ndecimal salary = 50000.00m;\n\n// Text types\nchar grade = \'A\';\nstring name = "Alice";\n\n// Boolean\nbool isStudent = true;\n\n// Type inference\nvar city = "New York"; // string\nvar count = 42;        // int\n\nConsole.WriteLine($"Name: {name}, Age: {age}, City: {city}");',
                        'language': 'csharp',
                        'explanation': 'This shows how to declare variables of different types. Notice the suffixes: f for float, m for decimal. The underscore in 8_000_000_000 is a digit separator for readability.',
                        'output': 'Name: Alice, Age: 25, City: New York',
                    },
                    {
                        'title': 'Type Conversion',
                        'code': '// Implicit conversion (safe)\nint myInt = 100;\ndouble myDouble = myInt;  // Automatically converts\nConsole.WriteLine(myDouble); // 100\n\n// Explicit conversion (casting)\ndouble pi = 3.14159;\nint piInt = (int)pi;  // Truncates to 3\nConsole.WriteLine(piInt); // 3\n\n// Using Convert class\nstring number = "123";\nint parsed = Convert.ToInt32(number);\nConsole.WriteLine(parsed + 1); // 124\n\n// Parse method\nint fromParse = int.Parse("456");\nConsole.WriteLine(fromParse); // 456',
                        'language': 'csharp',
                        'explanation': 'C# offers multiple ways to convert between types. Implicit conversion is automatic when no data loss occurs. Explicit casting tells the compiler you know what you are doing. The Convert class and Parse methods are used for string-to-number conversions.',
                        'output': '100\n3\n124\n456',
                    },
                ],
                'common_mistakes': [
                    {
                        'mistake': 'Using uninitialized variables',
                        'explanation': 'C# does not allow you to use a variable that has not been assigned a value. Always initialize your variables before using them.',
                        'correct_code': 'int count;  // Declaration\ncount = 10;  // Assignment\nConsole.WriteLine(count); // OK\n\n// Better: int count = 10; // Declaration + initialization',
                    },
                    {
                        'mistake': 'Forgetting type suffixes (f, m, L)',
                        'explanation': 'Without the suffix, the compiler may treat a literal as a different type. For example, 3.14 is a double by default, not a float.',
                        'correct_code': 'float f = 3.14f;    // f suffix required\ndecimal d = 19.99m;  // m suffix required\nlong l = 100L;       // L suffix optional but clear',
                    },
                ],
                'exercises': [
                    {
                        'title': 'Temperature Converter',
                        'description': 'Write a program that converts Celsius to Fahrenheit. Ask the user for a Celsius temperature and display the Fahrenheit equivalent.\nFormula: F = (C × 9/5) + 32',
                        'starter_code': 'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.Write("Enter temperature in Celsius: ");\n        // Your code here\n    }\n}',
                        'solution_code': 'using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.Write("Enter temperature in Celsius: ");\n        double celsius = double.Parse(Console.ReadLine());\n        double fahrenheit = (celsius * 9 / 5) + 32;\n        Console.WriteLine($"{celsius}°C = {fahrenheit}°F");\n    }\n}',
                        'hint': 'Use double.Parse() or Convert.ToDouble() to read the decimal input. Remember the order of operations: multiplication happens before addition.',
                        'difficulty': 'easy',
                    },
                ],
            },
        ]

        self._create_modules_with_content(course, modules_data)

    def _create_intermediate_course(self):
        course, _ = Course.objects.get_or_create(
            slug='intermediate-csharp',
            defaults={
                'title': 'Intermediate C#',
                'short_description': 'Dive deeper into OOP, LINQ, async programming, and more advanced C# concepts.',
                'description': 'Take your C# skills to the next level. This course covers object-oriented programming principles, LINQ, asynchronous programming, delegates, events, and file handling.',
                'icon': '📗',
                'difficulty': 'intermediate',
                'order': 2,
                'estimated_hours': 20,
                'is_published': True,
            }
        )

        modules_data = [
            {
                'title': 'Object-Oriented Programming',
                'slug': 'oop-principles',
                'description': 'Master inheritance, polymorphism, and encapsulation',
                'order': 1,
                'estimated_minutes': 90,
                'lessons': [
                    {
                        'title': 'Understanding OOP',
                        'slug': 'understanding-oop',
                        'order': 1,
                        'estimated_minutes': 20,
                        'xp_reward': 15,
                        'content': '''
<h2>Understanding Object-Oriented Programming</h2>
<p>Object-Oriented Programming (OOP) is a programming paradigm that organizes code around objects rather than functions and logic. An object is a self-contained entity that contains both data (fields) and behavior (methods).</p>

<h3>The Four Pillars of OOP</h3>
<ol>
<li><strong>Encapsulation:</strong> Bundling data and methods that operate on that data within a single unit, hiding internal state</li>
<li><strong>Inheritance:</strong> Creating new classes based on existing ones, reusing code and establishing relationships</li>
<li><strong>Polymorphism:</strong> The ability of objects to take multiple forms, allowing the same method to behave differently based on the object</li>
<li><strong>Abstraction:</strong> Hiding complex implementation details and showing only essential features</li>
</ol>

<h3>Classes and Objects</h3>
<p>A class is a blueprint for creating objects. It defines the properties and methods that objects of that type will have.</p>
                        ''',
                        'content_diagram': 'graph TD\n    A[Class Blueprint] --> B[Object 1]\n    A --> C[Object 2]\n    A --> D[Object 3]\n    B --> E[Properties]\n    B --> F[Methods]\n    style A fill:#4ade80,color:#000\n    style B fill:#60a5fa,color:#000\n    style C fill:#60a5fa,color:#000\n    style D fill:#60a5fa,color:#000',
                    },
                    {
                        'title': 'Inheritance',
                        'slug': 'inheritance',
                        'order': 2,
                        'estimated_minutes': 25,
                        'xp_reward': 15,
                        'content': '''
<h2>Inheritance</h2>
<p>Inheritance allows a class to inherit members (fields, methods, properties) from another class. The class being inherited from is called the base class (or parent), and the class that inherits is called the derived class (or child).</p>

<h3>Key Concepts</h3>
<ul>
<li>C# supports single inheritance (a class can only inherit from one base class)</li>
<li>Use the <code>:</code> symbol to specify inheritance</li>
<li>The <code>base</code> keyword accesses members of the base class</li>
<li>Use <code>virtual</code> in the base class and <code>override</code> in the derived class to modify behavior</li>
<li>The <code>sealed</code> keyword prevents further inheritance</li>
</ul>

<h3>Benefits</h3>
<ul>
<li>Code reuse - write once, use in multiple places</li>
<li>Establishes hierarchical relationships</li>
<li>Polymorphic behavior - treat derived objects as base type</li>
<li>Extensibility - add new functionality without modifying existing code</li>
</ul>
                        ''',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'Inheritance Example',
                        'code': '// Base class\npublic class Animal\n{\n    public string Name { get; set; }\n    \n    public Animal(string name)\n    {\n        Name = name;\n    }\n    \n    public virtual void MakeSound()\n    {\n        Console.WriteLine("Some generic sound");\n    }\n}\n\n// Derived class\npublic class Dog : Animal\n{\n    public Dog(string name) : base(name) { }\n    \n    public override void MakeSound()\n    {\n        Console.WriteLine("Woof! Woof!");\n    }\n    \n    public void Fetch()\n    {\n        Console.WriteLine($"{Name} is fetching the ball");\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Animal animal = new Dog("Buddy");\n        animal.MakeSound(); // Woof! Woof! (polymorphism)\n        // animal.Fetch(); // Error: Animal doesn\'t have Fetch\n        \n        Dog dog = (Dog)animal;\n        dog.Fetch(); // Buddy is fetching the ball\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'Dog inherits from Animal. The virtual/override keywords enable polymorphism. The base class reference can point to a derived class object, but you need a cast to access derived-specific members.',
                        'output': 'Woof! Woof!\nBuddy is fetching the ball',
                    },
                    {
                        'title': 'Abstract Classes and Interfaces',
                        'code': '// Abstract class - cannot be instantiated directly\npublic abstract class Shape\n{\n    public abstract double GetArea(); // No implementation\n    \n    public void Display()\n    {\n        Console.WriteLine($"Area: {GetArea()}");\n    }\n}\n\n// Interface - contract for capabilities\npublic interface IDrawable\n{\n    void Draw();\n    string Color { get; set; }\n}\n\n// Concrete class implementing both\npublic class Circle : Shape, IDrawable\n{\n    public double Radius { get; set; }\n    public string Color { get; set; }\n    \n    public Circle(double radius)\n    {\n        Radius = radius;\n        Color = "Black";\n    }\n    \n    public override double GetArea() => Math.PI * Radius * Radius;\n    \n    public void Draw()\n    {\n        Console.WriteLine($"Drawing a {Color} circle");\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'Abstract classes provide partial implementation. Interfaces define contracts (what to do, not how). A class can inherit one abstract class but implement multiple interfaces.',
                        'output': '',
                    },
                ],
                'exercises': [
                    {
                        'title': 'Vehicle Hierarchy',
                        'description': 'Create a Vehicle base class with properties Speed and Start(). Then create Car and Bicycle classes that inherit from Vehicle. Car should have a NumberOfDoors property and override Start() to print "Car engine started". Bicycle should override Start() to print "Ready to ride".',
                        'starter_code': 'using System;\n\npublic class Vehicle\n{\n    // Your code here\n}\n\nclass Program\n{\n    static void Main()\n    {\n        // Test your classes\n    }\n}',
                        'solution_code': 'using System;\n\npublic class Vehicle\n{\n    public string Speed { get; set; } = "0 mph";\n    \n    public virtual void Start()\n    {\n        Console.WriteLine("Vehicle starting...");\n    }\n}\n\npublic class Car : Vehicle\n{\n    public int NumberOfDoors { get; set; }\n    \n    public override void Start()\n    {\n        Console.WriteLine("Car engine started");\n    }\n}\n\npublic class Bicycle : Vehicle\n{\n    public override void Start()\n    {\n        Console.WriteLine("Ready to ride");\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Vehicle car = new Car { NumberOfDoors = 4 };\n        Vehicle bike = new Bicycle();\n        \n        car.Start(); // Car engine started\n        bike.Start(); // Ready to ride\n    }\n}',
                        'hint': 'Use the virtual keyword in the base class and override in derived classes to change behavior.',
                        'difficulty': 'medium',
                    },
                ],
            },
        ]

        self._create_modules_with_content(course, modules_data)

    def _create_advanced_course(self):
        course, _ = Course.objects.get_or_create(
            slug='advanced-csharp',
            defaults={
                'title': 'Advanced C#',
                'short_description': 'Master design patterns, DI, multithreading, performance optimization, and Roslyn.',
                'description': 'Advanced C# concepts including Dependency Injection, Design Patterns, SOLID principles, multithreading, memory management, performance optimization, and Roslyn-based source generators.',
                'icon': '📕',
                'difficulty': 'advanced',
                'order': 3,
                'estimated_hours': 25,
                'is_published': True,
            }
        )

        modules_data = [
            {
                'title': 'Dependency Injection & SOLID',
                'slug': 'di-solid',
                'description': 'Learn DI principles, SOLID, and how to write maintainable code',
                'order': 1,
                'estimated_minutes': 90,
                'lessons': [
                    {
                        'title': 'SOLID Principles',
                        'slug': 'solid-principles',
                        'order': 1,
                        'estimated_minutes': 30,
                        'xp_reward': 20,
                        'content': '''
<h2>SOLID Principles</h2>
<p>SOLID is an acronym for five design principles that make software designs more understandable, flexible, and maintainable.</p>

<h3>S - Single Responsibility Principle (SRP)</h3>
<p>A class should have only one reason to change. Each class should be responsible for a single part of the functionality.</p>
<p><strong>Bad:</strong> A Report class that generates data, formats HTML, and sends emails</p>
<p><strong>Good:</strong> Separate ReportGenerator, ReportFormatter, and EmailSender classes</p>

<h3>O - Open/Closed Principle (OCP)</h3>
<p>Software entities should be open for extension but closed for modification.</p>
<p><strong>Bad:</strong> A switch statement that needs modification for each new shape type</p>
<p><strong>Good:</strong> Polymorphic inheritance that allows adding new shapes without changing existing code</p>

<h3>L - Liskov Substitution Principle (LSP)</h3>
<p>Derived classes must be substitutable for their base classes without breaking the program.</p>
<p><strong>Bad:</strong> A Rectangle class with SetWidth/SetHeight, and a Square that violates expectations</p>
<p><strong>Good:</strong> Using composition or a common abstract base</p>

<h3>I - Interface Segregation Principle (ISP)</h3>
<p>Clients should not be forced to depend on interfaces they do not use.</p>
<p><strong>Bad:</strong> A large IWorker interface with Work, Eat, Sleep methods for robots that don't eat</p>
<p><strong>Good:</strong> Separate IWorkable, IFeedable, ISleepable interfaces</p>

<h3>D - Dependency Inversion Principle (DIP)</h3>
<p>High-level modules should not depend on low-level modules. Both should depend on abstractions.</p>
<p><strong>Bad:</strong> Business logic directly instantiating database classes</p>
<p><strong>Good:</strong> Depending on interfaces injected via constructor</p>
                        ''',
                        'content_diagram': 'graph TD\n    S[SRP: One responsibility] --> SOLID\n    O[OCP: Open for extension] --> SOLID\n    L[LSP: Substitutable] --> SOLID\n    I[ISP: Segregated interfaces] --> SOLID\n    D[DIP: Depend on abstractions] --> SOLID',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'Dependency Injection Example',
                        'code': '// Interface abstraction\npublic interface IMessageService\n{\n    void SendMessage(string message);\n}\n\n// Concrete implementation\npublic class EmailService : IMessageService\n{\n    public void SendMessage(string message)\n    {\n        Console.WriteLine($"Sending email: {message}");\n    }\n}\n\npublic class SmsService : IMessageService\n{\n    public void SendMessage(string message)\n    {\n        Console.WriteLine($"Sending SMS: {message}");\n    }\n}\n\n// High-level class depends on abstraction\npublic class NotificationService\n{\n    private readonly IMessageService _messageService;\n    \n    // Dependency Injection via constructor\n    public NotificationService(IMessageService messageService)\n    {\n        _messageService = messageService;\n    }\n    \n    public void Notify(string message)\n    {\n        _messageService.SendMessage(message);\n    }\n}\n\n// Usage\nclass Program\n{\n    static void Main()\n    {\n        var emailNotifier = new NotificationService(new EmailService());\n        emailNotifier.Notify("Hello via DI!");\n        \n        var smsNotifier = new NotificationService(new SmsService());\n        smsNotifier.Notify("Hello via SMS!");\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'Dependency Injection decouples high-level modules from low-level implementations. NotificationService only knows about IMessageService, not EmailService or SmsService. This makes the code testable, flexible, and maintainable.',
                        'output': 'Sending email: Hello via DI!\nSending SMS: Hello via SMS!',
                    },
                ],
            },
            {
                'title': 'Design Patterns',
                'slug': 'design-patterns',
                'description': 'Learn common design patterns used in real-world applications',
                'order': 2,
                'estimated_minutes': 90,
                'lessons': [
                    {
                        'title': 'Introduction to Design Patterns',
                        'slug': 'intro-design-patterns',
                        'order': 1,
                        'estimated_minutes': 20,
                        'xp_reward': 20,
                        'content': '''
<h2>Design Patterns</h2>
<p>Design patterns are reusable solutions to common problems in software design. They are templates for how to solve problems that can be adapted to different situations.</p>

<h3>Categories</h3>
<ul>
<li><strong>Creational:</strong> Object creation mechanisms (Singleton, Factory, Builder)</li>
<li><strong>Structural:</strong> Class and object composition (Adapter, Decorator, Facade)</li>
<li><strong>Behavioral:</strong> Communication between objects (Observer, Strategy, Command)</li>
</ul>
                        ''',
                    },
                    {
                        'title': 'Singleton Pattern',
                        'slug': 'singleton-pattern',
                        'order': 2,
                        'estimated_minutes': 25,
                        'xp_reward': 20,
                        'content': '''
<h2>Singleton Pattern</h2>
<p>Singleton ensures a class has only one instance and provides a global point of access to it.</p>

<h3>When to Use</h3>
<ul>
<li>Logging services</li>
<li>Configuration managers</li>
<li>Database connection pools</li>
<li>Cache managers</li>
<li>Thread pools</li>
</ul>

<h3>Implementation Guidelines</h3>
<ul>
<li>Private constructor to prevent external instantiation</li>
<li>Static member to hold the single instance</li>
<li>Thread-safety for concurrent access</li>
<li>Consider using Lazy<T> for deferred initialization</li>
</ul>
                        ''',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'Thread-Safe Singleton',
                        'code': 'public class ConfigurationManager\n{\n    // Lazy initialization - thread safe by default\n    private static readonly Lazy<ConfigurationManager> _instance =\n        new Lazy<ConfigurationManager>(() => new ConfigurationManager());\n    \n    private ConfigurationManager()\n    {\n        // Load configuration\n        Console.WriteLine("Configuration loaded");\n    }\n    \n    public static ConfigurationManager Instance => _instance.Value;\n    \n    public string GetSetting(string key)\n    {\n        return $"Value for {key}";\n    }\n}\n\n// Usage\nclass Program\n{\n    static void Main()\n    {\n        var config1 = ConfigurationManager.Instance;\n        var config2 = ConfigurationManager.Instance;\n        \n        Console.WriteLine($"Same instance: {ReferenceEquals(config1, config2)}");\n        Console.WriteLine(config1.GetSetting("Database"));\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'Using Lazy<T> provides thread-safe lazy initialization without explicit locking. The instance is created only when first accessed. ReferenceEquals proves both variables point to the same object.',
                        'output': 'Configuration loaded\nSame instance: True\nValue for Database',
                    },
                    {
                        'title': 'Factory Pattern',
                        'code': '// Product interface\npublic interface IShape\n{\n    void Draw();\n}\n\n// Concrete products\npublic class Circle : IShape\n{\n    public void Draw() => Console.WriteLine("Drawing a Circle");\n}\n\npublic class Square : IShape\n{\n    public void Draw() => Console.WriteLine("Drawing a Square");\n}\n\n// Factory\npublic static class ShapeFactory\n{\n    public static IShape CreateShape(string shapeType)\n    {\n        return shapeType.ToLower() switch\n        {\n            "circle" => new Circle(),\n            "square" => new Square(),\n            _ => throw new ArgumentException($"Unknown shape: {shapeType}")\n        };\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        IShape shape = ShapeFactory.CreateShape("circle");\n        shape.Draw();\n        \n        shape = ShapeFactory.CreateShape("square");\n        shape.Draw();\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'The Factory pattern encapsulates object creation. The client code only knows about IShape, not the concrete classes. New shapes can be added without changing client code.',
                        'output': 'Drawing a Circle\nDrawing a Square',
                    },
                ],
                'exercises': [
                    {
                        'title': 'Repository Pattern',
                        'description': 'Implement the Repository pattern for managing a list of products. Create IProductRepository, InMemoryProductRepository, and Product class. Include methods for Add, GetAll, and GetById.',
                        'starter_code': 'using System;\nusing System.Collections.Generic;\n\npublic class Product\n{\n    public int Id { get; set; }\n    public string Name { get; set; }\n    public decimal Price { get; set; }\n}\n\n// Your code here\n\nclass Program\n{\n    static void Main()\n    {\n        // Test your repository\n    }\n}',
                        'solution_code': 'using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\npublic class Product\n{\n    public int Id { get; set; }\n    public string Name { get; set; }\n    public decimal Price { get; set; }\n}\n\npublic interface IProductRepository\n{\n    void Add(Product product);\n    IEnumerable<Product> GetAll();\n    Product GetById(int id);\n}\n\npublic class InMemoryProductRepository : IProductRepository\n{\n    private List<Product> _products = new();\n    private int _nextId = 1;\n    \n    public void Add(Product product)\n    {\n        product.Id = _nextId++;\n        _products.Add(product);\n    }\n    \n    public IEnumerable<Product> GetAll() => _products;\n    \n    public Product GetById(int id) => _products.FirstOrDefault(p => p.Id == id);\n}\n\nclass Program\n{\n    static void Main()\n    {\n        IProductRepository repo = new InMemoryProductRepository();\n        repo.Add(new Product { Name = "Laptop", Price = 999.99m });\n        repo.Add(new Product { Name = "Mouse", Price = 29.99m });\n        \n        foreach (var product in repo.GetAll())\n        {\n            Console.WriteLine($"{product.Id}: {product.Name} - ${product.Price}");\n        }\n    }\n}',
                        'hint': 'Use List<Product> internally. Generate IDs automatically. Return IEnumerable<Product> from GetAll for flexibility.',
                        'difficulty': 'medium',
                    },
                ],
            },
        ]

        self._create_modules_with_content(course, modules_data)

    def _create_desktop_course(self):
        course, _ = Course.objects.get_or_create(
            slug='desktop-development',
            defaults={
                'title': 'Desktop GUI Development',
                'short_description': 'Master WPF, WinUI 3, Avalonia, and MAUI for building professional desktop applications.',
                'description': 'The main focus of this platform. Learn every major desktop UI framework for C#, from Windows Forms through modern WinUI 3 and cross-platform Avalonia.',
                'icon': '🖥️',
                'difficulty': 'intermediate',
                'order': 4,
                'estimated_hours': 30,
                'is_published': True,
            }
        )

        modules_data = [
            {
                'title': 'Windows Forms',
                'slug': 'windows-forms',
                'description': 'Classic desktop UI development with Windows Forms',
                'order': 1,
                'estimated_minutes': 120,
                'lessons': [
                    {
                        'title': 'Introduction to Windows Forms',
                        'slug': 'intro-winforms',
                        'order': 1,
                        'estimated_minutes': 20,
                        'xp_reward': 15,
                        'content': '''
<h2>Introduction to Windows Forms</h2>
<p>Windows Forms (WinForms) is a UI framework for building Windows desktop applications. It provides a rich set of controls and a visual designer.</p>

<h3>Key Features</h3>
<ul>
<li>Rapid application development with drag-and-drop designer</li>
<li>Rich set of built-in controls</li>
<li>Event-driven programming model</li>
<li>Data binding support</li>
<li>Mature and stable technology</li>
</ul>

<h3>Creating a Windows Forms App</h3>
<p>To create a Windows Forms app in Visual Studio:</p>
<ol>
<li>File → New → Project</li>
<li>Select "Windows Forms App (.NET Framework)" or "Windows Forms App" (.NET 6+)</li>
<li>Name your project and click Create</li>
<li>Drag controls from the Toolbox onto the Form designer</li>
<li>Double-click controls to create event handlers</li>
</ol>
                        ''',
                    },
                    {
                        'title': 'Common Controls',
                        'slug': 'winforms-controls',
                        'order': 2,
                        'estimated_minutes': 30,
                        'xp_reward': 15,
                        'content': '''
<h2>Common Windows Forms Controls</h2>
<p>Windows Forms provides a comprehensive set of controls for building user interfaces.</p>

<h3>Basic Input Controls</h3>
<ul>
<li><strong>TextBox:</strong> Single/multi-line text input</li>
<li><strong>Button:</strong> Clickable button</li>
<li><strong>CheckBox:</strong> Boolean selection</li>
<li><strong>RadioButton:</strong> Mutually exclusive options</li>
<li><strong>ComboBox:</strong> Dropdown list</li>
<li><strong>ListBox:</strong> Selectable list</li>
<li><strong>NumericUpDown:</strong> Numeric input with arrows</li>
<li><strong>DateTimePicker:</strong> Date/time selection</li>
</ul>

<h3>Display Controls</h3>
<ul>
<li><strong>Label:</strong> Read-only text</li>
<li><strong>PictureBox:</strong> Display images</li>
<li><strong>DataGridView:</strong> Tabular data display with editing</li>
<li><strong>ListView:</strong> Item list with multiple views</li>
<li><strong>TreeView:</strong> Hierarchical data display</li>
<li><strong>WebBrowser:</strong> Embedded web browser</li>
</ul>

<h3>Container Controls</h3>
<ul>
<li><strong>Panel:</strong> Group of controls</li>
<li><strong>GroupBox:</strong> Labeled group</li>
<li><strong>TabControl:</strong> Tabbed interface</li>
<li><strong>SplitContainer:</strong> Resizable panels</li>
<li><strong>FlowLayoutPanel:</strong> Automatic layout</li>
<li><strong>TableLayoutPanel:</strong> Grid-based layout</li>
</ul>
                        ''',
                    },
                    {
                        'title': 'Events and Event Handling',
                        'slug': 'winforms-events',
                        'order': 3,
                        'estimated_minutes': 25,
                        'xp_reward': 15,
                        'content': '''
<h2>Events and Event Handling in Windows Forms</h2>
<p>Windows Forms uses an event-driven programming model. Controls raise events (like Click, TextChanged, MouseDown) and your code handles these events to respond to user actions.</p>

<h3>Event Handler Pattern</h3>
<p>An event handler is a method that is called when an event occurs. The standard pattern uses two parameters: sender (the object that raised the event) and EventArgs (event data).</p>

<h3>Common Events</h3>
<ul>
<li><strong>Click:</strong> Mouse click on a control</li>
<li><strong>TextChanged:</strong> Text content changed</li>
<li><strong>SelectedIndexChanged:</strong> Selection changed in a list</li>
<li><strong>FormClosing:</strong> Form is about to close</li>
<li><strong>Load:</strong> Form is loaded (good for initialization)</li>
<li><strong>KeyPress:</strong> Key was pressed</li>
<li><strong>MouseClick:</strong> Detailed mouse click info</li>
</ul>
                        ''',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'Basic WinForms App',
                        'code': 'using System;\nusing System.Windows.Forms;\n\npublic class MainForm : Form\n{\n    private TextBox nameTextBox;\n    private Button greetButton;\n    private Label resultLabel;\n    \n    public MainForm()\n    {\n        this.Text = "Greeting App";\n        this.Size = new System.Drawing.Size(400, 200);\n        \n        // Create label\n        var nameLabel = new Label\n        {\n            Text = "Enter your name:",\n            Location = new System.Drawing.Point(20, 20),\n            Size = new System.Drawing.Size(120, 25)\n        };\n        \n        // Create textbox\n        nameTextBox = new TextBox\n        {\n            Location = new System.Drawing.Point(150, 20),\n            Size = new System.Drawing.Size(200, 25)\n        };\n        \n        // Create button\n        greetButton = new Button\n        {\n            Text = "Greet Me!",\n            Location = new System.Drawing.Point(150, 60),\n            Size = new System.Drawing.Size(100, 30)\n        };\n        greetButton.Click += GreetButton_Click;\n        \n        // Create result label\n        resultLabel = new Label\n        {\n            Location = new System.Drawing.Point(20, 110),\n            Size = new System.Drawing.Size(330, 30),\n            Font = new System.Drawing.Font("Arial", 12, System.Drawing.FontStyle.Bold)\n        };\n        \n        // Add controls to form\n        this.Controls.AddRange(new Control[] { nameLabel, nameTextBox, greetButton, resultLabel });\n    }\n    \n    private void GreetButton_Click(object sender, EventArgs e)\n    {\n        string name = nameTextBox.Text.Trim();\n        if (!string.IsNullOrEmpty(name))\n        {\n            resultLabel.Text = $"Hello, {name}! Welcome to WinForms!";\n        }\n        else\n        {\n            MessageBox.Show("Please enter a name.", "Input Required",\n                MessageBoxButtons.OK, MessageBoxIcon.Warning);\n        }\n    }\n    \n    [STAThread]\n    static void Main()\n    {\n        Application.EnableVisualStyles();\n        Application.SetCompatibleTextRenderingDefault(false);\n        Application.Run(new MainForm());\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'This creates a Windows Forms application programmatically. Controls are created and configured in the constructor. Event handlers are attached using += syntax. Application.Run() starts the message loop.',
                        'output': 'Opens a window with a textbox, button, and greeting label.',
                    },
                ],
                'mini_projects': [
                    {
                        'title': 'Simple Calculator',
                        'description': 'Build a calculator with buttons for digits 0-9, operations (+, -, *, /), equals, and clear.',
                        'requirements': 'Create a form with a display TextBox and buttons. Handle button clicks to build expressions and evaluate them.',
                        'starter_code': 'public partial class CalculatorForm : Form\n{\n    private string currentInput = "";\n    private string currentOperator = "";\n    private double firstOperand = 0;\n    \n    public CalculatorForm()\n    {\n        InitializeComponent();\n    }\n}',
                        'difficulty': 'beginner',
                        'order': 1,
                    },
                ],
            },
            {
                'title': 'WPF - Windows Presentation Foundation',
                'slug': 'wpf',
                'description': 'Modern desktop UI with XAML, MVVM, and data binding',
                'order': 2,
                'estimated_minutes': 150,
                'lessons': [
                    {
                        'title': 'Introduction to WPF and XAML',
                        'slug': 'intro-wpf-xaml',
                        'order': 1,
                        'estimated_minutes': 25,
                        'xp_reward': 20,
                        'content': '''
<h2>Introduction to WPF and XAML</h2>
<p>Windows Presentation Foundation (WPF) is Microsoft's modern framework for building desktop applications. It uses XAML (eXtensible Application Markup Language) for declarative UI design.</p>

<h3>Why WPF?</h3>
<ul>
<li>Separation of concerns (UI in XAML, logic in code-behind)</li>
<li>Powerful data binding system</li>
<li>Hardware-accelerated rendering via DirectX</li>
<li>Rich styling and templating</li>
<li>MVVM architecture support</li>
<li>Animation and multimedia support</li>
</ul>

<h3>XAML Basics</h3>
<p>XAML is an XML-based markup language that describes the UI. Elements in XAML map to .NET types.</p>
                        ''',
                        'content_diagram': 'graph LR\n    A[XAML File] --> B[UI Definition]\n    C[Code-Behind] --> D[Logic/Events]\n    E[ViewModel] --> F[Data Binding]\n    B --> G[Compiled BAML]\n    G --> H[WPF Runtime]\n    D --> H\n    F --> H',
                    },
                    {
                        'title': 'The MVVM Pattern',
                        'slug': 'mvvm-pattern',
                        'order': 2,
                        'estimated_minutes': 30,
                        'xp_reward': 20,
                        'content': '''
<h2>The MVVM Pattern</h2>
<p>MVVM (Model-View-ViewModel) is the recommended architectural pattern for WPF applications. It separates the application into three layers.</p>

<h3>MVVM Layers</h3>
<ul>
<li><strong>Model:</strong> Domain data and business logic (plain C# classes)</li>
<li><strong>View:</strong> XAML files that define the UI (what users see)</li>
<li><strong>ViewModel:</strong> Intermediate layer that prepares data for the view and handles user commands</li>
</ul>

<h3>Benefits</h3>
<ul>
<li>Testability - ViewModels can be unit tested</li>
<li>Maintainability - Clear separation of concerns</li>
<li>Reusability - ViewModels can work with multiple views</li>
<li>Designer/Developer workflow - Designers can work on XAML while developers code</li>
</ul>

<h3>Core MVVM Components</h3>
<ul>
<li><strong>INotifyPropertyChanged:</strong> Interface that notifies the view of property changes</li>
<li><strong>ICommand:</strong> Interface for handling user actions</li>
<li><strong>Data Binding:</strong> Connects View properties to ViewModel properties</li>
</ul>
                        ''',
                        'content_diagram': 'graph TD\n    A[View - XAML] -->|Data Binding| B[ViewModel]\n    B -->|Commands| A\n    B --> C[Model]\n    C -->|Notifications| B\n    A -->|User Actions| B',
                    },
                    {
                        'title': 'Data Binding in WPF',
                        'slug': 'wpf-data-binding',
                        'order': 3,
                        'estimated_minutes': 30,
                        'xp_reward': 20,
                        'content': '''
<h2>Data Binding in WPF</h2>
<p>Data binding is the core of WPF. It connects UI elements to data sources and automatically synchronizes them.</p>

<h3>Binding Modes</h3>
<ul>
<li><strong>OneWay:</strong> Source → Target (display only)</li>
<li><strong>TwoWay:</strong> Source ↔ Target (editable data)</li>
<li><strong>OneTime:</strong> Source → Target once (static data)</li>
<li><strong>OneWayToSource:</strong> Target → Source (form inputs)</li>
</ul>

<h3>Binding Syntax</h3>
<p>In XAML, bindings use curly braces: {Binding PropertyName}</p>

<h3>INotifyPropertyChanged</h3>
<p>To notify the UI when a property changes, your ViewModel must implement INotifyPropertyChanged and raise the PropertyChanged event.</p>
                        ''',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'WPF MVVM Example',
                        'code': '// ViewModel\nusing System.ComponentModel;\nusing System.Windows.Input;\n\npublic class MainViewModel : INotifyPropertyChanged\n{\n    private string _name;\n    private string _greeting;\n    \n    public string Name\n    {\n        get => _name;\n        set\n        {\n            _name = value;\n            OnPropertyChanged(nameof(Name));\n        }\n    }\n    \n    public string Greeting\n    {\n        get => _greeting;\n        set\n        {\n            _greeting = value;\n            OnPropertyChanged(nameof(Greeting));\n        }\n    }\n    \n    public ICommand GreetCommand { get; }\n    \n    public MainViewModel()\n    {\n        GreetCommand = new RelayCommand(Greet);\n    }\n    \n    private void Greet()\n    {\n        Greeting = $"Hello, {Name}! Welcome to WPF MVVM!";\n    }\n    \n    public event PropertyChangedEventHandler PropertyChanged;\n    protected void OnPropertyChanged(string propertyName)\n    {\n        PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(propertyName));\n    }\n}\n\n// RelayCommand implementation\npublic class RelayCommand : ICommand\n{\n    private readonly Action _execute;\n    private readonly Func<bool> _canExecute;\n    \n    public RelayCommand(Action execute, Func<bool> canExecute = null)\n    {\n        _execute = execute ?? throw new ArgumentNullException(nameof(execute));\n        _canExecute = canExecute;\n    }\n    \n    public event EventHandler CanExecuteChanged\n    {\n        add => CommandManager.RequerySuggested += value;\n        remove => CommandManager.RequerySuggested -= value;\n    }\n    \n    public bool CanExecute(object parameter) => _canExecute?.Invoke() ?? true;\n    public void Execute(object parameter) => _execute();\n}',
                        'language': 'csharp',
                        'explanation': 'The ViewModel implements INotifyPropertyChanged to notify the UI of changes. ICommand is used for handling button clicks and other actions. RelayCommand is a common implementation of ICommand that wraps a delegate.',
                        'output': '',
                    },
                    {
                        'title': 'XAML View',
                        'code': '<Window x:Class="WpfApp.MainWindow"\n        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"\n        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"\n        Title="WPF MVVM Demo" Height="200" Width="400">\n    <Window.DataContext>\n        <local:MainViewModel />\n    </Window.DataContext>\n    <StackPanel Margin="20">\n        <Label Content="Enter your name:" FontWeight="Bold" />\n        <TextBox Text="{Binding Name, UpdateSourceTrigger=PropertyChanged}"\n                 Margin="0,5,0,10" Padding="5" />\n        <Button Content="Greet Me!" \n                Command="{Binding GreetCommand}"\n                Padding="10,5" Width="120" \n                HorizontalAlignment="Left" />\n        <TextBlock Text="{Binding Greeting}" \n                   FontSize="16" FontWeight="Bold" \n                   Margin="0,15,0,0" />\n    </StackPanel>\n</Window>',
                        'language': 'xml',
                        'explanation': 'The XAML view binds to ViewModel properties. TextBox uses TwoWay binding. Button uses Command binding. TextBlock displays the result through OneWay binding.',
                        'output': '',
                    },
                ],
                'mini_projects': [
                    {
                        'title': 'Task Manager WPF App',
                        'description': 'Create a WPF task manager with add/complete/delete functionality using MVVM.',
                        'requirements': 'Use ListBox with ItemTemplate, add Task class with IsCompleted property, implement AddTask and DeleteTask commands.',
                        'difficulty': 'intermediate',
                        'order': 1,
                    },
                ],
            },
        ]

        self._create_modules_with_content(course, modules_data)

    def _create_libraries_course(self):
        course, _ = Course.objects.get_or_create(
            slug='dotnet-libraries',
            defaults={
                'title': 'Libraries and Frameworks',
                'short_description': 'Master Entity Framework Core, Dapper, AutoMapper, Serilog, and other essential .NET libraries.',
                'description': 'Learn the most important .NET libraries and frameworks used in professional development, from ORMs to logging, validation, and MVVM toolkits.',
                'icon': '📚',
                'difficulty': 'intermediate',
                'order': 5,
                'estimated_hours': 20,
                'is_published': True,
            }
        )

        modules_data = [
            {
                'title': 'Entity Framework Core',
                'slug': 'entity-framework-core',
                'description': 'Learn the most popular .NET ORM',
                'order': 1,
                'estimated_minutes': 90,
                'lessons': [
                    {
                        'title': 'Introduction to EF Core',
                        'slug': 'intro-efcore',
                        'order': 1,
                        'estimated_minutes': 20,
                        'xp_reward': 15,
                        'content': '''
<h2>Introduction to Entity Framework Core</h2>
<p>Entity Framework Core (EF Core) is a modern object-database mapper for .NET. It lets you work with databases using C# objects, eliminating the need for most SQL code.</p>

<h3>Key Concepts</h3>
<ul>
<li><strong>DbContext:</strong> Represents a session with the database, used for querying and saving</li>
<li><strong>DbSet<T>:</strong> Represents a collection of entities that maps to a database table</li>
<li><strong>Entity:</strong> A C# class that maps to a database table</li>
<li><strong>Migrations:</strong> Automatic schema updates based on model changes</li>
<li><strong>LINQ Queries:</strong> Type-safe queries using C# syntax</li>
</ul>

<h3>Approaches</h3>
<ul>
<li><strong>Code First:</strong> Define C# classes first, generate database from code</li>
<li><strong>Database First:</strong> Generate C# classes from existing database</li>
<li><strong>Model First:</strong> Design model visually, generate both</li>
</ul>
                        ''',
                    },
                ],
                'code_examples': [
                    {
                        'title': 'EF Core Setup',
                        'code': '// Install packages:\n// dotnet add package Microsoft.EntityFrameworkCore.SqlServer\n// dotnet add package Microsoft.EntityFrameworkCore.Tools\n\n// Entity class\npublic class Product\n{\n    public int Id { get; set; }\n    public string Name { get; set; }\n    public decimal Price { get; set; }\n    public int CategoryId { get; set; }\n    public Category Category { get; set; }\n}\n\npublic class Category\n{\n    public int Id { get; set; }\n    public string Name { get; set; }\n    public ICollection<Product> Products { get; set; }\n}\n\n// DbContext\npublic class AppDbContext : DbContext\n{\n    public DbSet<Product> Products { get; set; }\n    public DbSet<Category> Categories { get; set; }\n    \n    protected override void OnConfiguring(DbContextOptionsBuilder options)\n    {\n        options.UseSqlServer(@"Server=(localdb)\\MSSQLLocalDB;Database=ProductsDB;");\n    }\n    \n    protected override void OnModelCreating(ModelBuilder modelBuilder)\n    {\n        modelBuilder.Entity<Product>()\n            .Property(p => p.Price)\n            .HasPrecision(18, 2);\n    }\n}\n\n// Usage\nusing (var db = new AppDbContext())\n{\n    var category = new Category { Name = "Electronics" };\n    db.Categories.Add(category);\n    db.SaveChanges();\n    \n    var product = new Product { Name = "Laptop", Price = 999.99m, CategoryId = category.Id };\n    db.Products.Add(product);\n    db.SaveChanges();\n    \n    var products = db.Products\n        .Include(p => p.Category)\n        .Where(p => p.Price > 500)\n        .OrderBy(p => p.Name)\n        .ToList();\n        \n    foreach (var p in products)\n    {\n        Console.WriteLine($"{p.Name} - {p.Category.Name} - ${p.Price}");\n    }\n}',
                        'language': 'csharp',
                        'explanation': 'EF Core uses a DbContext to manage database sessions. DbSet<T> properties represent tables. Migrations sync the database schema with your model classes. Include() loads related data (eager loading).',
                        'output': 'Laptop - Electronics - $999.99',
                    },
                ],
                'common_mistakes': [
                    {
                        'mistake': 'Not using async/await with EF Core operations',
                        'explanation': 'Database operations can be slow. Always use async methods like SaveChangesAsync(), ToListAsync(), FirstOrDefaultAsync() to avoid blocking threads.',
                        'correct_code': 'var products = await db.Products\n    .Where(p => p.Price > 500)\n    .ToListAsync();',
                    },
                    {
                        'mistake': 'Forgetting to call SaveChanges()',
                        'explanation': 'Changes made to entities are not persisted until SaveChanges() or SaveChangesAsync() is called. This is a common oversight.',
                        'correct_code': 'db.Products.Add(new Product { Name = "New Item", Price = 10 });\ndb.SaveChanges(); // Don\'t forget!',
                    },
                ],
            },
        ]

        self._create_modules_with_content(course, modules_data)

    def _create_projects(self):
        projects_data = [
            {
                'title': 'Calculator',
                'slug': 'calculator-app',
                'short_description': 'Build a fully functional calculator with WPF and MVVM',
                'description': 'Create a desktop calculator application that supports basic arithmetic operations, memory functions, and keyboard input.',
                'icon': '🔢',
                'difficulty': 'beginner',
                'estimated_hours': 3,
                'order': 1,
                'content': '''
<h2>Calculator Project Overview</h2>
<p>In this project, you will build a complete calculator application using WPF and the MVVM pattern.</p>

<h3>Features</h3>
<ul>
<li>Basic operations: +, -, *, /</li>
<li>Decimal point support</li>
<li>Clear and backspace</li>
<li>Memory functions (MC, MR, M+, M-)</li>
<li>Keyboard input support</li>
<li>History of calculations</li>
</ul>
''',
                'steps': [
                    {'title': 'Project Setup', 'content': '<p>Create a new WPF project and set up the MVVM structure with folders for Models, ViewModels, and Views.</p>', 'order': 1},
                    {'title': 'Calculator Model', 'content': '<p>Create the CalculatorModel class that handles the actual math operations.</p>', 'order': 2, 'code_snippet': 'public class CalculatorModel\n{\n    public double Add(double a, double b) => a + b;\n    public double Subtract(double a, double b) => a - b;\n    public double Multiply(double a, double b) => a * b;\n    public double Divide(double a, double b) => b != 0 ? a / b : throw new DivideByZeroException();\n}'},
                    {'title': 'Calculator ViewModel', 'content': '<p>Create the CalculatorViewModel with properties and commands for all calculator functions.</p>', 'order': 3},
                    {'title': 'XAML UI', 'content': '<p>Design the calculator UI with a Grid layout for buttons and a TextBlock for the display.</p>', 'order': 4},
                ],
            },
            {
                'title': 'Password Manager',
                'slug': 'password-manager',
                'short_description': 'Build a secure password manager with encryption',
                'description': 'Create a desktop password manager that securely stores credentials with AES encryption.',
                'icon': '🔐',
                'difficulty': 'advanced',
                'estimated_hours': 10,
                'order': 5,
                'content': '''
<h2>Password Manager Project</h2>
<p>Build a secure desktop password manager with AES-256 encryption, master password protection, and search functionality.</p>

<h3>Security Features</h3>
<ul>
<li>Master password authentication</li>
<li>AES-256 encryption for stored passwords</li>
<li>Clipboard auto-clear</li>
<li>Password generator</li>
<li>Secure memory handling</li>
</ul>
''',
                'steps': [
                    {'title': 'Encryption Service', 'content': '<p>Implement AES encryption/decryption service for secure password storage.</p>', 'order': 1},
                    {'title': 'Database Setup', 'content': '<p>Set up SQLite database with EF Core for storing encrypted credentials.</p>', 'order': 2},
                    {'title': 'Authentication', 'content': '<p>Implement master password login with password hashing.</p>', 'order': 3},
                    {'title': 'Main UI', 'content': '<p>Build the main interface with credential list, search, and CRUD operations.</p>', 'order': 4},
                ],
            },
        ]

        for proj_data in projects_data:
            steps = proj_data.pop('steps', [])
            proj, _ = GuidedProject.objects.get_or_create(
                slug=proj_data['slug'],
                defaults=proj_data
            )
            for i, step_data in enumerate(steps):
                ProjectStep.objects.get_or_create(
                    project=proj,
                    order=step_data['order'],
                    defaults=step_data
                )

    def _create_modules_with_content(self, course, modules_data):
        for i, mod_data in enumerate(modules_data):
            lessons_data = mod_data.pop('lessons', [])
            code_examples_data = mod_data.pop('code_examples', [])
            common_mistakes_data = mod_data.pop('common_mistakes', [])
            exercises_data = mod_data.pop('exercises', [])
            mini_projects_data = mod_data.pop('mini_projects', [])

            mod, _ = Module.objects.get_or_create(
                course=course,
                slug=mod_data['slug'],
                defaults=mod_data
            )

            for j, lesson_data in enumerate(lessons_data):
                lesson, _ = Lesson.objects.get_or_create(
                    module=mod,
                    slug=lesson_data['slug'],
                    defaults=lesson_data
                )

                # Add code examples
                for k, ce in enumerate(code_examples_data):
                    CodeExample.objects.get_or_create(
                        lesson=lesson,
                        title=ce['title'],
                        defaults=ce
                    )

                # Add common mistakes
                for k, cm in enumerate(common_mistakes_data):
                    CommonMistake.objects.get_or_create(
                        lesson=lesson,
                        mistake=cm['mistake'],
                        defaults=cm
                    )

                # Add exercises
                for k, ex in enumerate(exercises_data):
                    Exercise.objects.get_or_create(
                        lesson=lesson,
                        title=ex['title'],
                        defaults=ex
                    )

                # Add quiz for first lesson of each module
                if j == 0:
                    quiz, _ = Quiz.objects.get_or_create(
                        lesson=lesson,
                        title=f'{mod.title} Quiz',
                        defaults={
                            'description': f'Test your knowledge of {mod.title}',
                            'passing_score': 70,
                            'xp_reward': 50,
                            'time_limit_minutes': 15,
                        }
                    )
                    questions_data = [
                        {
                            'text': 'What is the correct way to declare a variable in C#?',
                            'question_type': 'multiple_choice',
                            'points': 10,
                            'answers': [
                                {'text': 'int x = 10;', 'is_correct': True},
                                {'text': 'x = 10;', 'is_correct': False},
                                {'text': 'variable x = 10;', 'is_correct': False},
                                {'text': 'int x == 10;', 'is_correct': False},
                            ]
                        },
                        {
                            'text': 'C# is a statically-typed language.',
                            'question_type': 'true_false',
                            'points': 10,
                            'answers': [
                                {'text': 'True', 'is_correct': True},
                                {'text': 'False', 'is_correct': False},
                            ]
                        },
                        {
                            'text': 'Which of the following are valid C# data types? (Select all that apply)',
                            'question_type': 'multiple_answer',
                            'points': 15,
                            'answers': [
                                {'text': 'int', 'is_correct': True},
                                {'text': 'string', 'is_correct': True},
                                {'text': 'boolean', 'is_correct': False},
                                {'text': 'double', 'is_correct': True},
                                {'text': 'decimal', 'is_correct': True},
                                {'text': 'number', 'is_correct': False},
                            ]
                        },
                    ]
                    for qd in questions_data:
                        answers_data = qd.pop('answers', [])
                        q, _ = Question.objects.get_or_create(
                            quiz=quiz,
                            text=qd['text'],
                            defaults=qd
                        )
                        for ad in answers_data:
                            Answer.objects.get_or_create(
                                question=q,
                                text=ad['text'],
                                defaults=ad
                            )

            # Add mini projects
            for mp in mini_projects_data:
                MiniProject.objects.get_or_create(
                    module=mod,
                    title=mp['title'],
                    defaults=mp
                )

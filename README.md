<img width="874" height="789" alt="image" src="https://github.com/user-attachments/assets/05790e97-07a3-4566-a1be-3b372a834b50" />
📌 About The Project
This project is part of AI in Compiler Design — specifically the Lexical Analysis & Code Generation phase.
The Natural Language → Code Parser allows users to type simple English sentences and automatically generates equivalent C code using pattern matching and NLP-style tokenization.

🎯 Features

✅ Convert English sentences to C code
✅ Token identification and display
✅ Supports loops, conditions, arithmetic, declarations
✅ Clean dark-themed GUI using Tkinter
✅ Error message for unrecognized input
✅ Beginner-friendly and easy to extend


🖥️ Screenshots
Input  : Print numbers from 1 to 10
Tokens : [KEYWORD: Print] → [WORD: numbers] → [WORD: from] → [NUMBER: 1] → [WORD: to] → [NUMBER: 10]
Output : for(int i=1; i<=10; i++)
             printf("%d\n", i);

📁 Project Structure
nl_code_parser/
├── main.py         ← GUI Application (run this)
├── parser.py       ← Core NL to Code Logic
├── patterns.py     ← Pattern Mappings
└── README.md       ← Project Documentation

⚙️ How to Run
1. Clone the Repository
bashgit clone https://github.com/CharuKanniga/Natural-Language-Code-Parse.git
cd nl-code-parser
2. Make Sure Python is Installed
bashpython --version

Requires Python 3.x

3. Run the Application
bashpython main.py

No extra installations needed — tkinter is built into Python ✅


💡 Example Inputs & Outputs
English InputGenerated C CodePrint numbers from 1 to 10for(int i=1; i<=10; i++) printf("%d\n", i);Find sum from 1 to 100int sum=0; for(int i=1; i<=100; i++) sum+=i;Check if 7 is evenif(7 % 2==0) printf("Even"); else printf("Odd");Factorial of 5int fact=1; for(int i=1; i<=5; i++) fact*=i;Declare integer countint count;Declare float salaryfloat salary;Read input nscanf("%d", &n);Print value xprintf("%d", x);Swap a and bint temp=a; a=b; b=temp;

🔧 How It Works
User Input (English)
        ↓
   Tokenizer
  (splits words, identifies numbers & keywords)
        ↓
  Pattern Matcher
  (matches keywords against known patterns)
        ↓
  Code Generator
  (fills template with extracted values)
        ↓
  C Code Output

🚀 Future Scope

🤖 Integrate GPT API for unlimited pattern support
🌐 Build a web version using Flask
🗣️ Add Voice Input support
🔤 Support Python & Java code generation
📚 Add more complex patterns (nested loops, functions)


🧑‍💻 Tech Stack
ToolPurposePython 3.xCore LanguageTkinterGUI Frameworkre (Regex)Pattern MatchingNLP ConceptsTokenization Logic

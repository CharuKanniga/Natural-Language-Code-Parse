# patterns.py — All NL to Code mappings

patterns = [
    {
        "keywords": ["print", "numbers", "from", "to"],
        "template": "for(int i={0}; i<={1}; i++)\n    printf(\"%d\\n\", i);"
    },
    {
        "keywords": ["check", "even", "odd"],
        "template": "if({0} % 2 == 0)\n    printf(\"Even\");\nelse\n    printf(\"Odd\");"
    },
    {
        "keywords": ["sum", "from", "to"],
        "template": "int sum=0;\nfor(int i={0}; i<={1}; i++)\n    sum += i;\nprintf(\"%d\", sum);"
    },
    {
        "keywords": ["swap"],
        "template": "int temp = {0};\n{0} = {1};\n{1} = temp;"
    },
    {
        "keywords": ["factorial"],
        "template": "int fact=1;\nfor(int i=1; i<={0}; i++)\n    fact *= i;\nprintf(\"%d\", fact);"
    },
    {
        "keywords": ["reverse", "string"],
        "template": "strrev({0});\nprintf(\"%s\", {0});"
    },
    {
        "keywords": ["declare", "integer"],
        "template": "int {0};"
    },
    {
        "keywords": ["declare", "float"],
        "template": "float {0};"
    },
    {
        "keywords": ["read", "input"],
        "template": "scanf(\"%d\", &{0});"
    },
    {
        "keywords": ["print", "value"],
        "template": "printf(\"%d\", {0});"
    }
]
# layer2_semantic.py

# ---------------- DOMAIN TEMPLATES ----------------

SOFTWARE_PROJECT = {
    "domain_type": "Software / Computer-Based System",
    "modules": [
        "User Interface",
        "Authentication Module",
        "Core Processing Logic",
        "Database Management"
    ],
    "workflow": [
        "User provides input",
        "System validates the input",
        "Processing logic executes",
        "Results are displayed to the user"
    ],
    "architecture": [
        "Frontend",
        "Backend Server",
        "Database"
    ]
}

SCIENCE_PROJECT = {
    "domain_type": "Scientific / Research System",
    "modules": [
        "Data Collection Module",
        "Data Preprocessing Module",
        "Analysis Engine",
        "Result Visualization Module"
    ],
    "workflow": [
        "Collect raw data",
        "Preprocess and clean data",
        "Perform analysis",
        "Visualize results"
    ],
    "architecture": [
        "Data Source",
        "Processing Engine",
        "Visualization Layer"
    ]
}

APPLICATION_PROJECT = {
    "domain_type": "Application-Oriented System",
    "modules": [
        "User Interface",
        "Application Logic",
        "Storage Module"
    ],
    "workflow": [
        "User interacts with the application",
        "System processes the request",
        "Response is generated"
    ],
    "architecture": [
        "Client Application",
        "Application Logic Layer",
        "Storage Layer"
    ]
}

GENERIC_PROJECT = {
    "domain_type": "Generic Information System",
    "modules": [
        "Input Module",
        "Processing Module",
        "Output Module"
    ],
    "workflow": [
        "Accept input",
        "Process input",
        "Generate output"
    ],
    "architecture": [
        "Input Layer",
        "Processing Layer",
        "Output Layer"
    ]
}

# ---------------- TEMPLATE SELECTION ----------------

def select_template(predicted_label: str):
    if predicted_label.startswith("comp"):
        return SOFTWARE_PROJECT
    elif predicted_label.startswith("sci"):
        return SCIENCE_PROJECT
    elif predicted_label.startswith("rec"):
        return APPLICATION_PROJECT
    else:
        return GENERIC_PROJECT

# ---------------- SEMANTIC EXPANSION ----------------

def semantic_expansion(predicted_label: str):
    template = select_template(predicted_label)
    return {
        "predicted_label": predicted_label,
        "project_type": template["domain_type"],
        "modules": template["modules"],
        "workflow": template["workflow"],
        "architecture": template["architecture"]
    }
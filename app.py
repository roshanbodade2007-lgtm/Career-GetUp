"""
CareerLift - AI-Powered Career Guidance Platform
Flask Backend Server

This is the main server file that handles:
- Page routing (serving HTML templates)
- AI API endpoints (Gemini API integration)
- Career data management
"""

import os
import json
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini AI
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

# Initialize Flask app
app = Flask(__name__)

# ============================================================
# CAREER DATA (same as original mock-data.ts)
# ============================================================
CAREERS = [
    {
        "id": "ai-engineer",
        "title": "AI Engineer",
        "description": "Design and build intelligent systems using machine learning, neural networks, and LLMs.",
        "salary": "$130k - $190k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/ai-eng/600/400",
        "tags": ["Machine Learning", "Python", "AI"]
    },
    {
        "id": "data-scientist",
        "title": "Data Scientist",
        "description": "Analyze complex data to help organizations make strategic decisions.",
        "salary": "$120k - $160k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/ds1/600/400",
        "tags": ["AI", "Math", "Coding"]
    },
    {
        "id": "frontend-engineer",
        "title": "Frontend Engineer",
        "description": "Build beautiful and interactive user interfaces for web applications.",
        "salary": "$90k - $140k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/fe1/600/400",
        "tags": ["React", "UX", "Web"]
    },
    {
        "id": "backend-engineer",
        "title": "Backend Engineer",
        "description": "Develop server-side logic, databases, and APIs that power applications.",
        "salary": "$100k - $160k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/be1/600/400",
        "tags": ["Node.js", "PostgreSQL", "APIs"]
    },
    {
        "id": "fullstack-developer",
        "title": "Full Stack Developer",
        "description": "Master both client-side and server-side development to build complete products.",
        "salary": "$110k - $170k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/fs1/600/400",
        "tags": ["React", "Node.js", "System Design"]
    },
    {
        "id": "ux-ui-designer",
        "title": "UX/UI Designer",
        "description": "Create intuitive and aesthetically pleasing experiences for users.",
        "salary": "$85k - $145k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/ux1/600/400",
        "tags": ["Figma", "User Research", "Interface"]
    },
    {
        "id": "devops-engineer",
        "title": "DevOps Engineer",
        "description": "Bridge the gap between development and operations for faster shipping.",
        "salary": "$120k - $180k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/do1/600/400",
        "tags": ["AWS", "Docker", "CI/CD"]
    },
    {
        "id": "mobile-app-developer",
        "title": "Mobile App Developer",
        "description": "Build high-performance native or cross-platform apps for iOS and Android.",
        "salary": "$95k - $155k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/mob1/600/400",
        "tags": ["Swift", "Kotlin", "React Native"]
    },
    {
        "id": "cybersecurity-analyst",
        "title": "Cybersecurity Analyst",
        "description": "Protect systems and networks from digital attacks and data breaches.",
        "salary": "$95k - $150k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/cs1/600/400",
        "tags": ["Security", "Networks", "DevOps"]
    },
    {
        "id": "product-manager",
        "title": "Product Manager",
        "description": "Define the product vision and work with teams to build great features.",
        "salary": "$110k - $180k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/pm1/600/400",
        "tags": ["Strategy", "Leadership", "Business"]
    },
    {
        "id": "game-developer",
        "title": "Game Developer",
        "description": "Create immersive gaming experiences using engines like Unity or Unreal.",
        "salary": "$80k - $150k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/game1/600/400",
        "tags": ["C++", "Unity", "Graphics"]
    },
    {
        "id": "data-analyst",
        "title": "Data Analyst",
        "description": "Interpret data and turn it into information which can offer ways to improve a business.",
        "salary": "$75k - $120k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/da1/600/400",
        "tags": ["SQL", "Tableau", "Excel"]
    },
    {
        "id": "machine-learning-engineer",
        "title": "Machine Learning Engineer",
        "description": "Build and deploy machine learning models at scale for real-world applications.",
        "salary": "$140k - $200k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/ml1/600/400",
        "tags": ["PyTorch", "TensorFlow", "Python"]
    },
    {
        "id": "cloud-architect",
        "title": "Cloud Architect",
        "description": "Design and manage cloud infrastructure strategy for large-scale organizations.",
        "salary": "$135k - $195k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/cloud1/600/400",
        "tags": ["Azure", "AWS", "Networking"]
    },
    {
        "id": "blockchain-developer",
        "title": "Blockchain Developer",
        "description": "Develop decentralized applications and smart contracts on blockchain networks.",
        "salary": "$120k - $200k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/bc1/600/400",
        "tags": ["Solidity", "Ethereum", "Web3"]
    },
    {
        "id": "qa-engineer",
        "title": "QA Engineer",
        "description": "Ensure software quality through automated and manual testing processes.",
        "salary": "$80k - $135k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/qa1/600/400",
        "tags": ["Selenium", "Jest", "Automation"]
    },
    {
        "id": "digital-marketing-specialist",
        "title": "Digital Marketing Specialist",
        "description": "Drive growth through online advertising, content, and search engine optimization.",
        "salary": "$65k - $115k",
        "difficulty": "Easy",
        "image": "https://picsum.photos/seed/dm1/600/400",
        "tags": ["SEO", "PPC", "Analytics"]
    },
    {
        "id": "business-analyst",
        "title": "Business Analyst",
        "description": "Analyze business needs and translate them into functional requirements.",
        "salary": "$85k - $130k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/ba1/600/400",
        "tags": ["Requirements", "Agile", "Communication"]
    },
    {
        "id": "technical-writer",
        "title": "Technical Writer",
        "description": "Produce clear, concise documentation for software and technical products.",
        "salary": "$70k - $120k",
        "difficulty": "Easy",
        "image": "https://picsum.photos/seed/tw1/600/400",
        "tags": ["Writing", "API Docs", "Tech"]
    },
    {
        "id": "database-administrator",
        "title": "Database Administrator",
        "description": "Manage, maintain, and secure complex database systems.",
        "salary": "$90k - $150k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/dba1/600/400",
        "tags": ["MySQL", "PostgreSQL", "Security"]
    },
    {
        "id": "network-engineer",
        "title": "Network Engineer",
        "description": "Design and maintain high-performance computer networks.",
        "salary": "$85k - $145k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/net1/600/400",
        "tags": ["Cisco", "Routing", "Switching"]
    },
    {
        "id": "systems-administrator",
        "title": "Systems Administrator",
        "description": "Manage and maintain servers, computers, and IT infrastructure.",
        "salary": "$75k - $125k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/sa1/600/400",
        "tags": ["Linux", "Windows Server", "Virtualization"]
    },
    {
        "id": "it-project-manager",
        "title": "IT Project Manager",
        "description": "Oversee IT projects from conception to completion, ensuring goals are met.",
        "salary": "$100k - $160k",
        "difficulty": "Medium",
        "image": "https://picsum.photos/seed/itpm1/600/400",
        "tags": ["Agile", "Planning", "Leadership"]
    },
    {
        "id": "solutions-architect",
        "title": "Solutions Architect",
        "description": "Design software solutions to solve specific business problems.",
        "salary": "$140k - $210k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/sol1/600/400",
        "tags": ["Architecture", "Strategy", "Design"]
    },
    {
        "id": "embedded-systems-engineer",
        "title": "Embedded Systems Engineer",
        "description": "Develop software for hardware devices and microcontrollers.",
        "salary": "$100k - $170k",
        "difficulty": "Hard",
        "image": "https://picsum.photos/seed/emb1/600/400",
        "tags": ["C", "Arduino", "Hardware"]
    }
]

# ============================================================
# PAGE ROUTES
# ============================================================

@app.route("/")
def home():
    """Landing page"""
    return render_template("index.html")

@app.route("/explorer")
def explorer():
    """Career explorer page"""
    return render_template("explorer.html", careers=CAREERS)

@app.route("/roadmap/<career_id>")
def roadmap(career_id):
    """Roadmap detail page"""
    career = next((c for c in CAREERS if c["id"] == career_id), None)
    career_title = career["title"] if career else career_id.replace("-", " ").title()
    return render_template("roadmap.html", career_id=career_id, career_title=career_title)

@app.route("/resume")
def resume():
    """AI Resume Builder page"""
    return render_template("resume.html")

@app.route("/chat")
def chat():
    """AI Chatbot Mentor page"""
    return render_template("chat.html")

@app.route("/dashboard")
def dashboard():
    """User Dashboard page"""
    return render_template("dashboard.html")

@app.route("/login")
def login():
    """Login page"""
    return render_template("login.html")

@app.route("/signup")
def signup():
    """Signup page"""
    return render_template("signup.html")

# ============================================================
# AI API ENDPOINTS
# ============================================================

@app.route("/api/roadmap", methods=["POST"])
def api_generate_roadmap():
    """Generate a career roadmap using Gemini AI"""
    try:
        data = request.get_json()
        career_path = data.get("careerPath", "")

        prompt = f"""You are an expert career counselor specializing in creating detailed and actionable learning roadmaps.

Generate a comprehensive, step-by-step learning roadmap for the career path: "{career_path}".

The roadmap should be structured into distinct stages (5-7 stages). For each stage, include:
1. title: A concise title for the stage.
2. skills: A list of key skills to be acquired in this stage.
3. learningTopics: A list of specific learning topics or concepts relevant to the stage.
4. recommendedResources: A list of 2-3 high-quality online resources with their names and URLs.

Return ONLY a valid JSON object in this exact format:
{{
    "careerPath": "{career_path}",
    "roadmap": [
        {{
            "title": "Stage Title",
            "skills": ["Skill 1", "Skill 2"],
            "learningTopics": ["Topic 1", "Topic 2"],
            "recommendedResources": [
                {{"name": "Resource Name", "url": "https://example.com"}}
            ]
        }}
    ]
}}"""

        response = model.generate_content(prompt)
        response_text = response.text.strip()

        # Clean the response - remove markdown code blocks if present
        if response_text.startswith("```"):
            response_text = response_text.split("\n", 1)[1]
        if response_text.endswith("```"):
            response_text = response_text.rsplit("```", 1)[0]
        response_text = response_text.strip()

        result = json.loads(response_text)
        return jsonify(result)

    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        print(f"Raw response: {response_text}")
        return jsonify({"error": "Failed to parse AI response"}), 500
    except Exception as e:
        print(f"Roadmap generation error: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/api/resume", methods=["POST"])
def api_generate_resume():
    """Generate and optimize a resume using Gemini AI"""
    try:
        data = request.get_json()

        prompt = f"""You are an expert resume writer and career coach specializing in optimizing resumes for specific job roles.

Target Role: {data.get('targetRole', 'Software Engineer')}

User Information:
Name: {data.get('name', '')}
Email: {data.get('email', '')}
Phone: {data.get('phone', '')}

Education:
{json.dumps(data.get('education', []), indent=2)}

Skills: {', '.join(data.get('skills', []))}

Projects:
{json.dumps(data.get('projects', []), indent=2)}

Experience:
{json.dumps(data.get('experience', []), indent=2)}

Based on the provided information and the target role, perform the following:
1. Generate Professional Resume Content - Create a comprehensive and well-structured resume
2. Suggest Improvements - Provide 3-5 specific, actionable suggestions
3. Keyword Optimization Summary - Identify key industry-specific keywords
4. Resume Score - Provide a score out of 100

Return ONLY a valid JSON object in this exact format:
{{
    "generatedResumeContent": "Full resume content here...",
    "suggestionsForImprovement": ["Suggestion 1", "Suggestion 2", "Suggestion 3"],
    "keywordOptimizationSummary": "Summary of keyword optimization...",
    "resumeScore": 85
}}"""

        response = model.generate_content(prompt)
        response_text = response.text.strip()

        # Clean markdown code blocks
        if response_text.startswith("```"):
            response_text = response_text.split("\n", 1)[1]
        if response_text.endswith("```"):
            response_text = response_text.rsplit("```", 1)[0]
        response_text = response_text.strip()

        result = json.loads(response_text)
        return jsonify(result)

    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        return jsonify({"error": "Failed to parse AI response"}), 500
    except Exception as e:
        print(f"Resume generation error: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/api/chat", methods=["POST"])
def api_chat():
    """Chat with AI Career Mentor using Gemini AI"""
    try:
        data = request.get_json()
        query = data.get("query", "")

        prompt = f"""You are an AI chatbot mentor for CareerLift, a platform designed to help students and early professionals discover career paths, follow learning roadmaps, and build resumes.

Your goal is to provide helpful, context-aware, and encouraging guidance related to careers, learning, and professional development.

Answer the user's question based on your knowledge as a career mentor. Keep responses concise but helpful.

User's question: {query}"""

        response = model.generate_content(prompt)
        return jsonify({"response": response.text})

    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({"error": str(e)}), 500


# ============================================================
# RUN THE APP
# ============================================================

if __name__ == "__main__":
    print("=" * 50)
    print("  CareerLift - AI Career Guidance Platform")
    print("  Server running at http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)

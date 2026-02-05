from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# Complete resume data based on your actual experience
resume_data = {
    "name": "Debashish Patnaik",
    "title": "Technical Consultant | Senior Software Engineer | Software Engineer",
    "location": "Bengaluru, India",
    "contact": {
        "phone": "06371617044",
        "email": "debashishatworkgmail.com"
    },
    "dob": "7th February 1998",
    
    "objective": "Cultivated a robust career spanning 4+ years in Telecommunications, Fintech, and Enterprise Data Management, focusing on fraud management, revenue assurance, and technical solution delivery. Pursuing to leverage expertise in technical solutions and stakeholder collaboration to drive business success in challenging environments.",
    
    "tech_stacks": {
        "Languages": ["Java", "Python", "SQL (Oracle)", "Shell/Bash", "Ruby", "Perl", "JavaScript/Node.js", "PL-SQL"],
        "Cloud & Infrastructure": ["AWS (S3, IAM, SSO)", "Kubernetes", "Docker", "Linux/Unix", "Hadoop"],
        "Databases": ["Oracle", "PostgreSQL", "Cassandra"],
        "Web Frameworks": ["Spring Boot", "Hibernate", "REST APIs"],
        "DevOps & Tools": ["Jenkins", "Git/Bitbucket", "CICD Pipelines", "ArgoCD", "Prometheus/Grafana"],
        "Specialized": ["Bloomberg Integration", "SFTP Automation", "Fraud Detection Systems", "Revenue Assurance", "Telecom OSS/BSS"],
    },
    
    "core_competencies": [
        "Java Full Stack Development",
        "Solution Design & Delivery",
        "Fraud Management Systems (Subex ROC FM)",
        "Revenue Assurance Systems (Subex ROC RA)",
        "Business & Technical Solution Development",
        "Rule Engine Optimization & Management",
        "Root Cause Analysis & Problem Resolution",
        "Technical Risk Mitigation",
        "Integration & Deployment using CICD Pipelines",
        "Requirement Gathering & Stakeholder Management",
        "Hadoop Cluster Optimization",
        "Product Roadmap & Service Delivery"
    ],
    
    "experience": [
        {
            "company": "Gresham Technologies",
            "role": "Technical Consultant",
            "duration": "Jan 2025 - Present",
            "location": "Bengaluru, India",
            "description": "Leading product roadmap and service delivery for enterprise data management solutions",
            "responsibilities": [
                "Designing and delivering innovative technical and business solutions for Bloomberg data integration and OPS360 platform",
                "Managing Bloomberg data loader implementation with N0.BB and C0 ADO processing",
                "Leading cross-functional teams on Gresham Prime EDM tools and best practices",
                "Collaborating with stakeholders to ensure solution alignment with business goals and compliance standards",
                "Spearheading end-to-end SFTP automation frameworks for enterprise data pipelines",
                "Leveraging technical expertise in Java, Python, Shell scripting, and cloud infrastructure for data delivery",
                "Defining service delivery strategies and product roadmap enhancements"
            ]
        },
        {
            "company": "Subex Limited",
            "role": "Senior Software Engineer",
            "duration": "Jan 2023 - Dec 2024",
            "location": "Bengaluru, India",
            "description": "Promoted to Senior Software Engineer after 2 years; Led fraud detection and revenue assurance solutions",
            "responsibilities": [
                "Managing design and delivery of innovative technical and business solutions for fraud management and revenue assurance",
                "Developing and refining fraud detection rules and workflows, mitigating financial risks while optimizing operational efficiency",
                "Leading solution architecture and implementation of client-specific telecom fraud management systems",
                "Acting as Subject Matter Expert (SME) by mentoring cross-functional teams on Subex ROC tools",
                "Designed and deployed end-to-end CICD pipelines using Jenkins, reducing deployment time and manual efforts",
                "Spearheading design and delivery of customized solutions using Java, Python, Shell scripting, Linux, and PL-SQL",
                "Completed 6-month onsite project for STC FM (Saudi Arabia) with exceptional client appreciation"
            ]
        },
        {
            "company": "Subex Limited",
            "role": "Software Engineer (Java Full Stack Developer)",
            "duration": "Sept 2021 - Dec 2022",
            "location": "Bengaluru, India",
            "description": "Full stack Java developer working on fraud management and revenue assurance systems",
            "responsibilities": [
                "Developed Java-based backend services for Subex ROC FM and ROC RA systems using Spring Boot and Hibernate",
                "Assisted in development and optimization of fraud detection rules, contributing to overall effectiveness of fraud management systems",
                "Collaborated with senior analysts on performance analysis of fraud management modules",
                "Participated in cross-departmental meetings to align fraud management strategies with business objectives",
                "Contributed to UAT methodologies, ensuring solutions aligned with technical specifications and requirements",
                "Worked on integration and deployment of fraud detection solutions across multiple telecom projects",
                "Developed REST APIs for internal and external fraud detection integrations"
            ]
        }
    ],
    
    "projects": [
        {
            "name": "Bloomberg Data Loader - EBRD Project",
            "company": "Gresham Technologies",
            "duration": "2025",
            "description": "End-to-end Bloomberg data integration pipeline for OPS360 environment with N0.BB and C0 ADO processing",
            "tech": ["Bloomberg API", "Shell Scripting", "Python", "SFTP", "Kubernetes", "AWS S3", "Oracle SQL", "Java"],
            "achievements": [
                "Implemented automated Bloomberg data ingestion with real-time validation",
                "Designed N0.BB (source) and C0 (consolidated) ADO architecture",
                "Created SFTP automation framework for batch file processing",
                "Established data propagation pipelines with zero-touch deployment"
            ]
        },
        {
            "name": "STC Fraud Management - Onsite Implementation",
            "company": "Subex Limited",
            "duration": "2024 (6 months onsite)",
            "description": "Complete fraud detection and revenue assurance implementation for Saudi Telecom Company",
            "tech": ["Subex ROC FM", "Java", "Python", "Shell Scripting", "Oracle SQL", "Linux"],
            "achievements": [
                "Led end-to-end project delivery on-site in Saudi Arabia",
                "Designed custom fraud detection rules for telecom operators",
                "Achieved 98% accuracy in fraud detection mechanisms",
                "Received exceptional client appreciation and recognition"
            ]
        },
        {
            "name": "CICD Pipeline Implementation",
            "company": "Subex Limited",
            "duration": "2023-2024",
            "description": "Designed and deployed enterprise-wide CICD pipelines for automated deployment",
            "tech": ["Jenkins", "Git/Bitbucket", "Docker", "Linux Shell Scripting"],
            "achievements": [
                "Reduced deployment time by 70%",
                "Eliminated manual deployment efforts through full automation",
                "Standardized deployment process across all projects",
                "Enabled faster release cycles for fraud management systems"
            ]
        },
        {
            "name": "Telecom OSS/BSS Integration Projects",
            "company": "Subex Limited",
            "duration": "2021-2024",
            "description": "Worked on multiple international telecom fraud management implementations",
            "tech": ["Subex ROC FM", "Subex ROC RA", "Java", "Spring Boot", "SQL", "Shell Scripting"],
            "clients": [
                "Steward Bank (Zimbabwe)",
                "Cyprus Telecom (Cyprus)",
                "INDOSAT (Indonesia) - FM & RA",
                "AIRTEL (Africa)",
                "ROBI (Bangladesh)",
                "Tunisia Telecom (Tunisia)",
                "DIGICEL (Jamaica)",
                "STC FM (Saudi Arabia/Kuwait)"
            ]
        }
    ],
    
    "education": [
        {
            "degree": "Bachelor of Technology (Hons.)",
            "field": "Computer Science Engineering",
            "institution": "Gandhi Institute of Engineering Technology, BPUT",
            "year": "2020"
        }
    ],
    
    "internship": [
        {
            "position": "Security Analyst Intern",
            "company": "Techdefence Labs",
            "location": "Ahmedabad",
            "duration": "Jan 2018 - May 2018",
            "responsibilities": [
                "Conducted vulnerability assessments and penetration testing for network infrastructure",
                "Analyzed security events and supported incident response efforts",
                "Contributed to development and implementation of security controls",
                "Prepared technical documentation ensuring quality standards and compliance"
            ]
        }
    ],
    
    "skills": {
        "Expert": [
            "Java Full Stack Development",
            "Spring Boot & Hibernate",
            "Fraud Detection Systems",
            "Revenue Assurance",
            "Shell Scripting & Bash",
            "Subex ROC FM/RA Systems",
            "CICD Pipelines (Jenkins)"
        ],
        "Advanced": [
            "Python",
            "SQL & Oracle",
            "REST API Development",
            "Linux Administration",
            "Bloomberg Integration",
            "SFTP & SSH Automation",
            "Git/Bitbucket",
            "Enterprise Data Management"
        ],
        "Intermediate": [
            "Kubernetes & Docker",
            "AWS Services",
            "Hadoop Cluster Optimization",
            "Cassandra",
            "Node.js",
            "Prometheus/Grafana",
            "ArgoCD",
            "Telecom OSS/BSS Systems"
        ]
    },
    
    "soft_skills": [
        "Quick Learner",
        "Critical Thinking",
        "Adaptability",
        "Innovation",
        "Stakeholder Management",
        "Team Leadership",
        "Communication",
        "Problem Solving",
        "Mentoring"
    ],
    
    "languages": [
        "English (Professional)",
        "Odia (Native)",
        "Hindi",
        "Telugu",
        "Bengali",
        "Assamese"
    ],
    
    "achievements": [
        "Earned 8 appreciation awards for exceptional technical achievements and timely project completions",
        "Consistently achieved top appraisal rating of 4/4 for three consecutive years",
        "Led successful 6-month onsite project for STC FM with exceptional client appreciation",
        "Managed end-to-end project delivery during resource challenges",
        "Recognized for outstanding technical excellence and continuous improvement",
        "Successfully transitioned from Software Engineer to Senior Software Engineer within 2 years",
        "Mentored junior developers on fraud management systems and best practices"
    ],
    
    "extracurricular": [
        "Winner of inter-university sports fest at NIST Berhampur, demonstrating leadership and strategic planning",
        "Organized and managed inter-college sports events, handling logistics and team selection",
        "Actively participated in blood donation drives, contributing to community health"
    ]
}

@app.route('/')
def home():
    return render_template('index.html', data=resume_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

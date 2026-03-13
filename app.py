from flask import Flask, render_template

app = Flask(__name__)

# Personal Data extracted from resume
PORTFOLIO_DATA = {
    "name": "Meganathan",
    "title": "Data Analyst | Python Developer",
    "about": "Entry-level Software Developer and Data Analyst with strong skills in Python, C/C++, SQL, and Power BI. Experienced in software development, data analysis, machine learning, and dashboard development through academic projects and an internship. Passionate about building data-driven applications and efficient software solutions to solve real-world problems.",
    "skills": [
        {"name": "Python & C/C++", "level": 90},
        {"name": "Data Analysis (Pandas, NumPy)", "level": 85},
        {"name": "Machine Learning", "level": 80},
        {"name": "Power BI & Excel", "level": 85},
        {"name": "SQL & MySQL", "level": 80}
    ],
    "experience": [
        {
            "role": "Data Analytics Intern",
            "company": "Senchola Technology Solutions",
            "duration": "Jan 2024 - May 2024",
            "description": "Analyzed customer behavior datasets using Python, SQL, and Power BI. Performed data cleaning, transformation, and exploratory data analysis using Pandas and NumPy. Developed interactive dashboards in Power BI to visualize KPIs and business performance metrics. Wrote optimized SQL queries to extract and manipulate large datasets. Generated actionable insights to support data-driven decision making."
        },
        {
            "role": "Soft Skill and Olympiad Exam Trainer",
            "company": "Luminen Service For Excellence",
            "duration": "2019 - 2021",
            "description": "Trained students in Mathematics and Aptitude for IMO Olympiad exams. Conducted sessions on communication skills and personality development. Helped students improve logical reasoning and problem-solving skills."
        }
    ],
    "projects_python": [
        {
            "title": "E-Commerce Customer Segmentation",
            "description": "A comprehensive clustering approach in a web-based platform to segment e-commerce customers. This project analyzes purchasing behavior to create targeted marketing profiles using advanced machine learning clustering techniques, enabling more personalized and effective customer engagement strategies.",
            "tech": ["Python", "Machine Learning", "Clustering"],
            "link": "https://doi.org/10.33093/jetap.2025.7.1.12",
            "images": ["img/ecommerce_segmentation_1773380716673.png"],
            "link_text": "View Publication"
        },
        {
            "title": "Ad-Optima: Predictive Engagement",
            "description": "A predictive advertising engagement system for e-commerce platforms. By leveraging a sophisticated Decision Tree machine learning approach, the predictive model identifies user ad-click behavior and product interest, significantly optimizing ad placement and ROI.",
            "tech": ["Python", "SQL", "Machine Learning", "Decision Trees"],
            "link": "https://www.irjmets.com/paperdetail.php?paperId=15b170dd1f862fabd85c7c2df048637e",
            "images": ["img/ad_optima_1773380736468.png"],
            "link_text": "View Publication"
        },
        {
            "title": "Car Price Prediction System",
            "description": "Built an end-to-end machine learning regression model to accurately predict vehicle prices from historical datasets. By analyzing numerical and categorical attributes such as brand, mileage, and condition, this project demonstrates strong proficiency in data preprocessing, feature engineering, and model evaluation using Pandas and NumPy.",
            "tech": ["Python", "Pandas", "NumPy", "Regression Models"],
            "link": "#",
            "images": ["img/car_price_1773380753810.png"]
        }
    ],
    "projects_powerbi": [
        {
            "title": "India Crop Production Analysis",
            "description": "Agricultural analysis tracking crop production by season, state, and specific crop types.",
            "tech": ["Power BI", "Interactive Visuals"],
            "link": "#",
            "images": ["img/crop_production_1.png", "img/crop_production_2.png"]
        },
        {
            "title": "Global YouTube Statistics",
            "description": "Analytical dashboard exploring top YouTubers across countries, categories, and earnings globally.",
            "tech": ["Power BI", "Dashboarding"],
            "link": "#",
            "images": ["img/youtube_stats_1.png"]
        },
        {
            "title": "Student Enrollment Analytics",
            "description": "Comprehensive dashboard visualizing student enrollment, qualifications, and placement readiness.",
            "tech": ["Power BI", "Data Visualization"],
            "link": "#",
            "images": ["img/student_analytics_1.png", "img/student_analytics_2.png"]
        },
        {
            "title": "Call Center Performance Tracker",
            "description": "Call center analytics tool tracking agent resolution rates, average answer speed, and issue topics.",
            "tech": ["Power BI", "Data Cleaning"],
            "link": "#",
            "images": ["img/call_center_1.png"]
        },
        {
            "title": "Customer Churn Analysis",
            "description": "Strategic dashboard analyzing customer churn rate against internet service, contract types, and demographics.",
            "tech": ["Power BI", "DAX"],
            "link": "#",
            "images": ["img/customer_churn_1.png"]
        },
        {
            "title": "Adventure Works Sales Dashboard",
            "description": "Sales and profit analysis dashboard built for Adventure Works, highlighting total cost and margins over time.",
            "tech": ["Power BI", "Data Modeling"],
            "link": "#",
            "images": ["img/adventure_works_1.png", "img/adventure_works_2.png", "img/adventure_works_3.png", "img/adventure_works_4.png"]
        },
        {
            "title": "IPL Teams Performance Stats",
            "description": "Detailed statistical breakdown of IPL teams' match outcomes and net run rates.",
            "tech": ["Power BI", "Analytics"],
            "link": "#",
            "images": ["img/ipl_stats_1.png", "img/ipl_stats_2.png", "img/ipl_stats_3.png"]
        }
    ],
    "projects_math": [
        {
            "title": "Rubik's Cube Algorithmic Solver",
            "description": "Designed a deep numerical hierarchical approach for solving a Rubik's Cube using advanced mathematical modeling. This ambitious algorithm translates the complex 3D rotational permutations of the puzzle into a discrete algebraic structure, calculating the most efficient path to resolution through combinatorial logic and optimal search algorithms.",
            "tech": ["Algorithms", "Discrete Math", "Combinatorics"],
            "link": "#",
            "images": ["img/rubiks_cube_1773380770972.png"]
        }
    ],
    "contact_email": "meganathan.data@gmail.com",
    "github": "https://github.com/meganathan-data",
    "linkedin": "https://www.linkedin.com/in/meganathan-data"
}

@app.route('/')
def home():
    return render_template('index.html', data=PORTFOLIO_DATA)

if __name__ == '__main__':
    import os
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

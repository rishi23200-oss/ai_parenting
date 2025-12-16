from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def child_info(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = int(request.POST.get('age'))
        gender = request.POST.get('gender')
        student_class = request.POST.get('student_class')

        # ------------------------------
        # AGE-BASED + CATEGORY LOGIC
        # ------------------------------
        # default empty containers
        recommendations = []
        mental = []
        physical = []
        academic = []
        psychological = []
        opportunities = []   # list of dict: {title, desc, link}
        books = []
        videos = []          # list of embed URLs (use /embed/VIDEO_ID)
        blogs = []           # simple text titles or links

        # Example rules — extend these as you like
        if age <= 5:
            recommendations = [
                "Focus on emotional bonding and routines",
                "Introduce basic shapes, colours and gentle story time",
                "Encourage play-based learning and motor skills"
            ]
            mental = ["Simple storytelling & picture books", "Play-based memory games"]
            physical = ["Tummy time (if infant)", "Short outdoor play (15-30 min)"]
            academic = ["Introduce alphabet, numbers via songs"]
            psychological = ["Provide safe space to express feelings"]
            opportunities = [
                {"title": "Local Playgroups", "desc": "Social play for toddlers", "link": "#"},
            ]
            books = ["Nursery Rhymes & Picture Books", "The Whole-Brained Child (parent read)"]
            videos = ["https://www.youtube.com/embed/dQw4w9WgXcQ"]  # replace with real parenting videos
            blogs = ["How to build secure attachment in infants"]

        elif 6 <= age <= 10:
            recommendations = [
                "Develop reading habit (daily 15–30 mins)",
                "Puzzles and math games to build logical thinking",
                "Limit screen time; encourage hands-on play"
            ]
            mental = ["Reading aloud, comprehension Q&A", "Memory games and puzzles"]
            physical = ["Enroll in a sport or dance class", "Daily outdoor play (30–60 mins)"]
            academic = ["Practice mental math & reading comprehension", "Introduce beginner coding (Scratch)"]
            psychological = ["Praise effort, not just results", "Establish simple routines"]
            opportunities = [
                {"title": "SOF / NSS Olympiads", "desc": "School-level Olympiads for Science/Math", "link": "https://sofworld.org/"},
                {"title": "Local Art & Sports Competitions", "desc": "Explore arts/sports", "link": "#"}
            ]
            books = ["The Magic of Thinking Big for Kids", "Brain Rules for Kids (selected chapters)"]
            videos = [
                "https://www.youtube.com/embed/VIDEO_ID1",
                "https://www.youtube.com/embed/VIDEO_ID2"
            ]
            blogs = ["Raising curious kids: practical tips", "Study habits for primary schoolers"]

        elif 11 <= age <= 13:
            recommendations = [
                "Monitor emotional changes; open communication",
                "Support academic planning and small projects",
                "Encourage a creative or technical hobby"
            ]
            mental = ["Project-based learning (science/art projects)", "Short research tasks"]
            physical = ["Team sports or martial arts", "Strengthen routine and sleep schedule"]
            academic = ["Start exam awareness (Olympiads/competitions)", "Time management basics"]
            psychological = ["Talk about peer pressure and feelings", "Teach problem solving"]
            opportunities = [
                {"title": "School Olympiads & Competitions", "desc": "Math/Science contests", "link": "#"},
                {"title": "Coding clubs (Scratch/Python)", "desc": "Beginner coding for kids", "link": "#"}
            ]
            books = ["How to Talk So Kids Will Listen", "Mindset for students (selected)"]
            # Videos (YouTube embed links)
            videos = [
                 "https://www.youtube.com/embed/VVkWZM1wMgs?si=5VmsfZM9ERFHPx9a"
                 "https://www.youtube.com/embed/VVkWZM1wMgs",
                 "https://www.youtube.com/embed/Z3YsLQtTi7c",
                ]
            

            blogs = ["Helping preteens manage emotions", "Project ideas for middle school"]

        elif 14 <= age <= 17:
            recommendations = [
                "Career exploration and soft-skills development",
                "Balance boards/boards prep with life skills",
                "Encourage internships, volunteering"
            ]
            mental = ["Critical thinking exercises", "Debates and public speaking practice"]
            physical = ["Regular gym / sport training", "Focus on nutrition & sleep"]
            academic = ["Exam strategy, subject choice counseling", "Competitive exam awareness"]
            psychological = ["Mental health check-ins", "Teach stress management techniques"]
            opportunities = [
                {"title": "Internships / Volunteering", "desc": "Early exposure to work", "link": "#"},
                {"title": "National level competitions", "desc": "Science fairs, hackathons", "link": "#"}
            ]
            books = ["Atomic Habits (apply to study routines)", "The 7 Habits of Highly Effective Teens"]
            videos = ["https://www.youtube.com/embed/VIDEO_ID4"]
            blogs = ["Preparing for higher education", "Building a portfolio and CV"]

        else:  # 18-21+
            recommendations = [
                "Focus on internships, apprenticeships, and career clarity",
                "Support higher education applications and skill development"
            ]
            mental = ["Career counselling & mentorship", "Goal planning"]
            physical = ["Fitness & long-term health habits"]
            academic = ["Entrance exam prep and application guidance"]
            psychological = ["Transition to independence", "Financial literacy basics"]
            opportunities = [
                {"title": "Internships & Apprenticeships", "desc": "Real-world experience", "link": "#"},
            ]
            books = ["Career guidance books", "Financial literacy books for youth"]
            videos = ["https://www.youtube.com/embed/VIDEO_ID5"]
            blogs = ["Transitioning to adulthood: a parent's guide"]

        # prepare context
        context = {
            'name': name,
            'age': age,
            'gender': gender,
            'student_class': student_class,
            'recommendations': recommendations,
            'mental': mental,
            'physical': physical,
            'academic': academic,
            'psychological': psychological,
            'opportunities': opportunities,
            'books': books,
            'videos': videos,
            'blogs': blogs,
        }

        return render(request, 'dashboard.html', context)

    return render(request, 'child_info.html')



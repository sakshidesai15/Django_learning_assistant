from django.core.management.base import BaseCommand
from learning.models import Subject, Topic, Resource

class Command(BaseCommand):
    help = 'Load comprehensive sample data with YouTube, articles, and interactive resources'

    def handle(self, *args, **options):
        self.stdout.write('Creating comprehensive sample data...')
        
        # Clear existing data
        Resource.objects.all().delete()
        Topic.objects.all().delete()
        Subject.objects.all().delete()
        
        # Create subjects
        subjects_data = [
            {'name': 'Web Development', 'description': 'Learn modern web development technologies and frameworks'},
            {'name': 'Data Science', 'description': 'Master data analysis, machine learning, and visualization'},
            {'name': 'Mobile Development', 'description': 'Build native and cross-platform mobile applications'},
            {'name': 'DevOps & Cloud', 'description': 'Infrastructure, deployment, and cloud technologies'}
        ]
        
        for subject_data in subjects_data:
            subject, created = Subject.objects.get_or_create(
                name=subject_data['name'],
                defaults={'description': subject_data['description']}
            )
            if created:
                self.stdout.write(f'Created subject: {subject.name}')
        
        # Create all content
        self.create_web_development_content()
        self.create_data_science_content()
        self.create_mobile_development_content()
        self.create_devops_content()
        
        total_resources = Resource.objects.count()
        self.stdout.write(self.style.SUCCESS(f'Created {total_resources} resources across all topics!'))
    
    def create_web_development_content(self):
        web_dev = Subject.objects.get(name='Web Development')
        
        # HTML & CSS Fundamentals
        html_css = Topic.objects.create(name='HTML & CSS Fundamentals', subject=web_dev, difficulty_level=2)
        
        html_css_resources = [
            # Videos
            {'title': 'HTML Crash Course For Absolute Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=UB1O30fR-EE', 'content': 'Complete HTML tutorial for beginners', 'difficulty': 1, 'time': 60},
            {'title': 'CSS Crash Course For Absolute Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=yfoY53QXEnI', 'content': 'Complete CSS tutorial from basics to advanced', 'difficulty': 2, 'time': 90},
            {'title': 'CSS Grid Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=jV8B24rSN5o', 'content': 'Master CSS Grid layout system', 'difficulty': 3, 'time': 25},
            # Articles
            {'title': 'MDN HTML Basics Guide', 'type': 'article', 'url': 'https://developer.mozilla.org/en-US/docs/Learn/Getting_started_with_the_web/HTML_basics', 'content': 'Official HTML documentation and tutorials', 'difficulty': 2, 'time': 45},
            {'title': 'CSS-Tricks Complete Guide to Flexbox', 'type': 'article', 'url': 'https://css-tricks.com/snippets/css/a-guide-to-flexbox/', 'content': 'Comprehensive flexbox reference and examples', 'difficulty': 3, 'time': 30},
            # Interactive
            {'title': 'FreeCodeCamp Responsive Web Design', 'type': 'interactive', 'url': 'https://www.freecodecamp.org/learn/responsive-web-design/', 'content': 'Interactive HTML and CSS coding challenges', 'difficulty': 2, 'time': 300},
            {'title': 'CSS Grid Garden', 'type': 'interactive', 'url': 'https://cssgridgarden.com/', 'content': 'Learn CSS Grid through interactive game', 'difficulty': 3, 'time': 45},
            {'title': 'Flexbox Froggy', 'type': 'interactive', 'url': 'https://flexboxfroggy.com/', 'content': 'Learn CSS Flexbox through interactive game', 'difficulty': 3, 'time': 30}
        ]
        
        for resource in html_css_resources:
            Resource.objects.create(topic=html_css, **resource)
        
        # JavaScript Basics
        js_basics = Topic.objects.create(name='JavaScript Basics', subject=web_dev, difficulty_level=4)
        js_basics.prerequisites.add(html_css)
        
        js_resources = [
            # Videos
            {'title': 'JavaScript Crash Course For Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=hdI2bqOjy3c', 'content': 'Complete JavaScript fundamentals course', 'difficulty': 3, 'time': 100},
            {'title': 'JavaScript ES6 Features', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=WZQc7RUAg18', 'content': 'Modern JavaScript features and syntax', 'difficulty': 4, 'time': 60},
            {'title': 'Async JavaScript Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=PoRJizFvM7s', 'content': 'Promises, async/await, and API calls', 'difficulty': 5, 'time': 45},
            # Articles
            {'title': 'MDN JavaScript Guide', 'type': 'article', 'url': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide', 'content': 'Comprehensive JavaScript documentation', 'difficulty': 4, 'time': 120},
            {'title': 'JavaScript.info Modern Tutorial', 'type': 'article', 'url': 'https://javascript.info/', 'content': 'Modern JavaScript tutorial with examples', 'difficulty': 4, 'time': 200},
            # Interactive
            {'title': 'JavaScript30 Challenge', 'type': 'interactive', 'url': 'https://javascript30.com/', 'content': '30 vanilla JavaScript coding challenges', 'difficulty': 5, 'time': 900},
            {'title': 'Codecademy JavaScript Course', 'type': 'interactive', 'url': 'https://www.codecademy.com/learn/introduction-to-javascript', 'content': 'Interactive JavaScript programming course', 'difficulty': 4, 'time': 600},
            {'title': 'FreeCodeCamp JavaScript Algorithms', 'type': 'interactive', 'url': 'https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/', 'content': 'JavaScript coding challenges and projects', 'difficulty': 5, 'time': 300}
        ]
        
        for resource in js_resources:
            Resource.objects.create(topic=js_basics, **resource)
        
        # React.js Development
        react_dev = Topic.objects.create(name='React.js Development', subject=web_dev, difficulty_level=6)
        react_dev.prerequisites.add(js_basics)
        
        react_resources = [
            # Videos
            {'title': 'React JS Course for Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=bMknfKXIFA8', 'content': 'Complete React tutorial with projects', 'difficulty': 5, 'time': 300},
            {'title': 'React Hooks Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=O6P86uwfdR0', 'content': 'Modern React with hooks explained', 'difficulty': 6, 'time': 90},
            {'title': 'React Context API Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=35lXWvCuM8o', 'content': 'State management with Context API', 'difficulty': 7, 'time': 45},
            # Articles
            {'title': 'React Official Documentation', 'type': 'article', 'url': 'https://react.dev/learn', 'content': 'Official React learning guide and references', 'difficulty': 6, 'time': 180},
            {'title': 'React Patterns Guide', 'type': 'article', 'url': 'https://reactpatterns.com/', 'content': 'Common React patterns and best practices', 'difficulty': 7, 'time': 90},
            # Interactive
            {'title': 'React Tutorial - Tic Tac Toe', 'type': 'interactive', 'url': 'https://react.dev/learn/tutorial-tic-tac-toe', 'content': 'Official React interactive tutorial', 'difficulty': 5, 'time': 120},
            {'title': 'Scrimba React Course', 'type': 'interactive', 'url': 'https://scrimba.com/learn/learnreact', 'content': 'Interactive React course with coding exercises', 'difficulty': 6, 'time': 480},
            {'title': 'React Challenges', 'type': 'interactive', 'url': 'https://react-challenges.vercel.app/', 'content': 'Practice React with coding challenges', 'difficulty': 6, 'time': 200}
        ]
        
        for resource in react_resources:
            Resource.objects.create(topic=react_dev, **resource)
    
    def create_data_science_content(self):
        data_science = Subject.objects.get(name='Data Science')
        
        # Python for Data Science
        python_ds = Topic.objects.create(name='Python for Data Science', subject=data_science, difficulty_level=4)
        
        python_resources = [
            # Videos
            {'title': 'Python for Data Science Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=LHBE6Q9XlzI', 'content': 'Complete Python data science tutorial', 'difficulty': 4, 'time': 720},
            {'title': 'Pandas Tutorial Complete', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=vmEHCJofslg', 'content': 'Master pandas for data analysis', 'difficulty': 4, 'time': 60},
            {'title': 'NumPy Tutorial for Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=QUT1VHiLmmI', 'content': 'NumPy arrays and numerical computing', 'difficulty': 4, 'time': 50},
            # Articles
            {'title': 'Pandas Official Documentation', 'type': 'article', 'url': 'https://pandas.pydata.org/docs/user_guide/index.html', 'content': 'Comprehensive pandas user guide', 'difficulty': 5, 'time': 240},
            {'title': 'Real Python Data Science Tutorials', 'type': 'article', 'url': 'https://realpython.com/tutorials/data-science/', 'content': 'Python data science articles and tutorials', 'difficulty': 5, 'time': 300},
            # Interactive
            {'title': 'Kaggle Learn Python', 'type': 'interactive', 'url': 'https://www.kaggle.com/learn/python', 'content': 'Interactive Python course for data science', 'difficulty': 4, 'time': 300},
            {'title': 'DataCamp Python Fundamentals', 'type': 'interactive', 'url': 'https://www.datacamp.com/courses/intro-to-python-for-data-science', 'content': 'Interactive Python data science course', 'difficulty': 4, 'time': 240},
            {'title': 'Jupyter Notebook Tutorials', 'type': 'interactive', 'url': 'https://jupyter.org/try', 'content': 'Try Jupyter notebooks for data analysis', 'difficulty': 3, 'time': 60}
        ]
        
        for resource in python_resources:
            Resource.objects.create(topic=python_ds, **resource)
        
        # Machine Learning Basics
        ml_basics = Topic.objects.create(name='Machine Learning Basics', subject=data_science, difficulty_level=7)
        ml_basics.prerequisites.add(python_ds)
        
        ml_resources = [
            # Videos
            {'title': 'Machine Learning Course - CS229', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=jGwO_UgTS7I', 'content': 'Stanford ML course by Andrew Ng', 'difficulty': 8, 'time': 1200},
            {'title': 'Machine Learning with Python', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=NWONeJKn6kc', 'content': 'Practical ML with Python and scikit-learn', 'difficulty': 6, 'time': 480},
            {'title': 'Deep Learning Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=aircAruvnKk', 'content': 'Neural networks and deep learning explained', 'difficulty': 8, 'time': 180},
            # Articles
            {'title': 'Scikit-learn User Guide', 'type': 'article', 'url': 'https://scikit-learn.org/stable/user_guide.html', 'content': 'Complete scikit-learn documentation', 'difficulty': 7, 'time': 360},
            {'title': 'Towards Data Science Articles', 'type': 'article', 'url': 'https://towardsdatascience.com/', 'content': 'Machine learning articles and tutorials', 'difficulty': 7, 'time': 120},
            # Interactive
            {'title': 'Kaggle Learn Machine Learning', 'type': 'interactive', 'url': 'https://www.kaggle.com/learn/machine-learning', 'content': 'Interactive ML course with exercises', 'difficulty': 6, 'time': 420},
            {'title': 'Google AI Education', 'type': 'interactive', 'url': 'https://ai.google/education/', 'content': 'Google machine learning courses', 'difficulty': 7, 'time': 600},
            {'title': 'Coursera ML Course', 'type': 'interactive', 'url': 'https://www.coursera.org/learn/machine-learning', 'content': 'Andrew Ng famous ML course', 'difficulty': 7, 'time': 3300}
        ]
        
        for resource in ml_resources:
            Resource.objects.create(topic=ml_basics, **resource)
    
    def create_mobile_development_content(self):
        mobile_dev = Subject.objects.get(name='Mobile Development')
        
        # React Native Development
        react_native = Topic.objects.create(name='React Native Development', subject=mobile_dev, difficulty_level=6)
        
        rn_resources = [
            # Videos
            {'title': 'React Native Tutorial for Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=0-S5a0eXPoc', 'content': 'Complete React Native mobile app development', 'difficulty': 6, 'time': 480},
            {'title': 'React Native Navigation', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=nQVCkqvU1uE', 'content': 'Navigation in React Native apps', 'difficulty': 7, 'time': 45},
            {'title': 'React Native Expo Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=eBN3Jn67T2M', 'content': 'Build apps with Expo framework', 'difficulty': 5, 'time': 120},
            # Articles
            {'title': 'React Native Official Docs', 'type': 'article', 'url': 'https://reactnative.dev/docs/getting-started', 'content': 'Official React Native documentation', 'difficulty': 6, 'time': 180},
            {'title': 'React Native Best Practices', 'type': 'article', 'url': 'https://blog.expo.dev/react-native-best-practices-a363c775d9b6', 'content': 'Best practices for React Native development', 'difficulty': 7, 'time': 60},
            # Interactive
            {'title': 'Expo Snack', 'type': 'interactive', 'url': 'https://snack.expo.dev/', 'content': 'Try React Native in browser', 'difficulty': 5, 'time': 60},
            {'title': 'React Native Elements', 'type': 'interactive', 'url': 'https://reactnativeelements.com/', 'content': 'UI components for React Native', 'difficulty': 6, 'time': 90}
        ]
        
        for resource in rn_resources:
            Resource.objects.create(topic=react_native, **resource)
        
        # Flutter Development
        flutter_dev = Topic.objects.create(name='Flutter Development', subject=mobile_dev, difficulty_level=6)
        
        flutter_resources = [
            # Videos
            {'title': 'Flutter Course for Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=VPvVD8t02U8', 'content': 'Complete Flutter cross-platform development', 'difficulty': 6, 'time': 2220},
            {'title': 'Flutter Widget Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=1gDhl4leEzA', 'content': 'Understanding Flutter widgets', 'difficulty': 5, 'time': 30},
            {'title': 'Flutter State Management', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=d_m5csmrf7I', 'content': 'State management in Flutter apps', 'difficulty': 7, 'time': 60},
            # Articles
            {'title': 'Flutter Official Documentation', 'type': 'article', 'url': 'https://docs.flutter.dev/', 'content': 'Complete Flutter development guide', 'difficulty': 6, 'time': 300},
            {'title': 'Flutter Widget Catalog', 'type': 'article', 'url': 'https://docs.flutter.dev/development/ui/widgets', 'content': 'Comprehensive widget reference', 'difficulty': 5, 'time': 120},
            # Interactive
            {'title': 'DartPad Online Editor', 'type': 'interactive', 'url': 'https://dartpad.dev/', 'content': 'Try Flutter/Dart in browser', 'difficulty': 5, 'time': 60},
            {'title': 'Flutter Codelabs', 'type': 'interactive', 'url': 'https://docs.flutter.dev/codelabs', 'content': 'Hands-on Flutter tutorials', 'difficulty': 6, 'time': 240}
        ]
        
        for resource in flutter_resources:
            Resource.objects.create(topic=flutter_dev, **resource)
    
    def create_devops_content(self):
        devops = Subject.objects.get(name='DevOps & Cloud')
        
        # Docker & Containerization
        docker_topic = Topic.objects.create(name='Docker & Containerization', subject=devops, difficulty_level=5)
        
        docker_resources = [
            # Videos
            {'title': 'Docker Tutorial for Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=3c-iBn73dDE', 'content': 'Complete Docker containerization course', 'difficulty': 5, 'time': 480},
            {'title': 'Docker Compose Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=SXwC9fSwct8', 'content': 'Multi-container applications with Compose', 'difficulty': 6, 'time': 30},
            {'title': 'Kubernetes Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=X48VuDVv0do', 'content': 'Container orchestration with Kubernetes', 'difficulty': 8, 'time': 240},
            # Articles
            {'title': 'Docker Official Documentation', 'type': 'article', 'url': 'https://docs.docker.com/get-started/', 'content': 'Complete Docker documentation and guides', 'difficulty': 5, 'time': 180},
            {'title': 'Best Practices for Dockerfiles', 'type': 'article', 'url': 'https://docs.docker.com/develop/dev-best-practices/', 'content': 'Docker development best practices', 'difficulty': 6, 'time': 45},
            # Interactive
            {'title': 'Play with Docker', 'type': 'interactive', 'url': 'https://labs.play-with-docker.com/', 'content': 'Try Docker in browser sandbox', 'difficulty': 5, 'time': 120},
            {'title': 'Katacoda Docker Scenarios', 'type': 'interactive', 'url': 'https://www.katacoda.com/courses/docker', 'content': 'Interactive Docker learning scenarios', 'difficulty': 5, 'time': 180}
        ]
        
        for resource in docker_resources:
            Resource.objects.create(topic=docker_topic, **resource)
        
        # AWS Cloud Fundamentals
        aws_topic = Topic.objects.create(name='AWS Cloud Fundamentals', subject=devops, difficulty_level=6)
        
        aws_resources = [
            # Videos
            {'title': 'AWS Cloud Practitioner Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=3hLmDS179YE', 'content': 'AWS fundamentals and core services', 'difficulty': 6, 'time': 240},
            {'title': 'AWS Lambda Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=eOBq__h4OJ4', 'content': 'Serverless computing with Lambda', 'difficulty': 7, 'time': 25},
            {'title': 'AWS EC2 Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=TsRBftzZsQo', 'content': 'Virtual servers with EC2', 'difficulty': 5, 'time': 30},
            # Articles
            {'title': 'AWS Documentation', 'type': 'article', 'url': 'https://docs.aws.amazon.com/', 'content': 'Complete AWS service documentation', 'difficulty': 6, 'time': 300},
            {'title': 'AWS Well-Architected Framework', 'type': 'article', 'url': 'https://aws.amazon.com/architecture/well-architected/', 'content': 'AWS architecture best practices', 'difficulty': 8, 'time': 120},
            # Interactive
            {'title': 'AWS Free Tier', 'type': 'interactive', 'url': 'https://aws.amazon.com/free/', 'content': 'Hands-on AWS with free tier', 'difficulty': 6, 'time': 480},
            {'title': 'AWS Training and Certification', 'type': 'interactive', 'url': 'https://aws.amazon.com/training/', 'content': 'Official AWS training courses', 'difficulty': 7, 'time': 600}
        ]
        
        for resource in aws_resources:
            Resource.objects.create(topic=aws_topic, **resource)
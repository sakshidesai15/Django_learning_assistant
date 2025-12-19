# learning/management/commands/load_enhanced_data.py
from django.core.management.base import BaseCommand
from learning.models import Subject, Topic, Resource

class Command(BaseCommand):
    help = 'Load comprehensive enhanced learning data with unique topics and resources'

    def handle(self, *args, **options):
        self.stdout.write('Adding enhanced learning resources...')
        
        # Create additional subjects (if they don't exist)
        additional_subjects = [
            {'name': 'Cybersecurity', 'description': 'Information security, ethical hacking, and digital forensics'},
            {'name': 'Game Development', 'description': 'Video game design, programming, and development'},
            {'name': 'Database Systems', 'description': 'Database design, SQL, NoSQL, and data management'},
            {'name': 'Artificial Intelligence', 'description': 'AI algorithms, neural networks, and intelligent systems'},
            {'name': 'UI/UX Design', 'description': 'User interface design, user experience, and design thinking'},
            {'name': 'Blockchain Technology', 'description': 'Cryptocurrencies, smart contracts, and decentralized applications'}
        ]
        
        for subject_data in additional_subjects:
            subject, created = Subject.objects.get_or_create(
                name=subject_data['name'],
                defaults={'description': subject_data['description']}
            )
            if created:
                self.stdout.write(f'Created new subject: {subject.name}')
        
        # Add content for all subjects
        self.add_enhanced_web_development()
        self.add_enhanced_data_science()
        self.add_cybersecurity_content()
        self.add_game_development_content()
        self.add_database_content()
        self.add_ai_content()
        self.add_ui_ux_content()
        self.add_blockchain_content()
        self.add_advanced_topics()
        
        total_subjects = Subject.objects.count()
        total_topics = Topic.objects.count()
        total_resources = Resource.objects.count()
        
        self.stdout.write(self.style.SUCCESS(
            f'Enhanced database complete! {total_subjects} subjects, {total_topics} topics, {total_resources} resources'
        ))

    def add_enhanced_web_development(self):
        web_dev = Subject.objects.get(name='Web Development')
        
        # Advanced JavaScript
        advanced_js, created = Topic.objects.get_or_create(
            name='Advanced JavaScript & ES6+',
            subject=web_dev,
            defaults={'difficulty_level': 6, 'estimated_hours': 40}
        )
        
        if created:
            advanced_js_resources = [
                {'title': 'JavaScript Design Patterns', 'type': 'article', 'url': 'https://addyosmani.com/resources/essentialjsdesignpatterns/book/', 'content': 'Essential JavaScript design patterns for developers', 'difficulty': 7, 'time': 180},
                {'title': 'You Don\'t Know JS Book Series', 'type': 'article', 'url': 'https://github.com/getify/You-Dont-Know-JS', 'content': 'Deep dive into JavaScript mechanisms', 'difficulty': 8, 'time': 600},
                {'title': 'JavaScript Event Loop Explained', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=8aGhZQkoFbQ', 'content': 'Understanding JavaScript event loop and async behavior', 'difficulty': 7, 'time': 27},
                {'title': 'Advanced JavaScript Course - Wes Bos', 'type': 'interactive', 'url': 'https://es6.io/', 'content': 'ES6+ features and modern JavaScript', 'difficulty': 6, 'time': 480},
                {'title': 'JavaScript Algorithms and Data Structures', 'type': 'interactive', 'url': 'https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/', 'content': 'Problem solving with JavaScript', 'difficulty': 7, 'time': 300}
            ]
            for resource in advanced_js_resources:
                Resource.objects.create(topic=advanced_js, **resource)

        # Node.js Backend Development
        nodejs_topic, created = Topic.objects.get_or_create(
            name='Node.js Backend Development',
            subject=web_dev,
            defaults={'difficulty_level': 6, 'estimated_hours': 50}
        )
        
        if created:
            nodejs_resources = [
                {'title': 'Node.js Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=TlB_eWDSMt4', 'content': 'Complete Node.js backend development course', 'difficulty': 6, 'time': 420},
                {'title': 'Express.js Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=L72fhGm1tfE', 'content': 'Building REST APIs with Express.js', 'difficulty': 6, 'time': 90},
                {'title': 'Node.js Official Documentation', 'type': 'article', 'url': 'https://nodejs.org/en/docs/', 'content': 'Comprehensive Node.js documentation', 'difficulty': 6, 'time': 240},
                {'title': 'RESTful API Design Best Practices', 'type': 'article', 'url': 'https://restfulapi.net/', 'content': 'REST API design principles and patterns', 'difficulty': 5, 'time': 60},
                {'title': 'Node.js Crash Course Projects', 'type': 'interactive', 'url': 'https://www.freecodecamp.org/news/nodejs-full-course/', 'content': 'Build real Node.js applications', 'difficulty': 6, 'time': 360}
            ]
            for resource in nodejs_resources:
                Resource.objects.create(topic=nodejs_topic, **resource)

        # TypeScript Development
        typescript_topic, created = Topic.objects.get_or_create(
            name='TypeScript for Web Development',
            subject=web_dev,
            defaults={'difficulty_level': 5, 'estimated_hours': 30}
        )
        
        if created:
            typescript_resources = [
                {'title': 'TypeScript Handbook', 'type': 'article', 'url': 'https://www.typescriptlang.org/docs/', 'content': 'Official TypeScript documentation and guide', 'difficulty': 5, 'time': 240},
                {'title': 'TypeScript Tutorial for Beginners', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=BwuLxPH8IDs', 'content': 'Complete TypeScript course from basics', 'difficulty': 5, 'time': 180},
                {'title': 'TypeScript with React', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=Z5iWr6Srsj8', 'content': 'Using TypeScript in React applications', 'difficulty': 6, 'time': 60},
                {'title': 'TypeScript Playground', 'type': 'interactive', 'url': 'https://www.typescriptlang.org/play', 'content': 'Try TypeScript in browser', 'difficulty': 4, 'time': 60},
                {'title': 'Execute Program TypeScript Course', 'type': 'interactive', 'url': 'https://www.executeprogram.com/courses/typescript', 'content': 'Interactive TypeScript learning', 'difficulty': 5, 'time': 300}
            ]
            for resource in typescript_resources:
                Resource.objects.create(topic=typescript_topic, **resource)

    def add_enhanced_data_science(self):
        data_science = Subject.objects.get(name='Data Science')
        
        # Data Visualization
        dataviz_topic, created = Topic.objects.get_or_create(
            name='Data Visualization with Python',
            subject=data_science,
            defaults={'difficulty_level': 5, 'estimated_hours': 25}
        )
        
        if created:
            dataviz_resources = [
                {'title': 'Matplotlib Complete Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=3Xc3CA655Y4', 'content': 'Master matplotlib for data visualization', 'difficulty': 5, 'time': 120},
                {'title': 'Seaborn Tutorial Complete', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=6GUZXDef2U0', 'content': 'Statistical visualization with seaborn', 'difficulty': 5, 'time': 90},
                {'title': 'Plotly Python Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=GGL6U0k8WYA', 'content': 'Interactive visualizations with Plotly', 'difficulty': 6, 'time': 60},
                {'title': 'Python Data Visualization Cookbook', 'type': 'article', 'url': 'https://python-graph-gallery.com/', 'content': 'Python visualization examples and code', 'difficulty': 5, 'time': 180},
                {'title': 'Kaggle Data Visualization Course', 'type': 'interactive', 'url': 'https://www.kaggle.com/learn/data-visualization', 'content': 'Interactive data visualization course', 'difficulty': 5, 'time': 240}
            ]
            for resource in dataviz_resources:
                Resource.objects.create(topic=dataviz_topic, **resource)

        # Deep Learning with TensorFlow
        deeplearning_topic, created = Topic.objects.get_or_create(
            name='Deep Learning with TensorFlow',
            subject=data_science,
            defaults={'difficulty_level': 8, 'estimated_hours': 60}
        )
        
        if created:
            dl_resources = [
                {'title': 'TensorFlow 2.0 Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=tPYj3fFJGjk', 'content': 'Complete TensorFlow 2.0 deep learning course', 'difficulty': 8, 'time': 420},
                {'title': 'Deep Learning Specialization', 'type': 'interactive', 'url': 'https://www.coursera.org/specializations/deep-learning', 'content': 'Andrew Ng deep learning specialization', 'difficulty': 8, 'time': 1800},
                {'title': 'TensorFlow Official Tutorials', 'type': 'article', 'url': 'https://www.tensorflow.org/tutorials', 'content': 'Official TensorFlow learning resources', 'difficulty': 7, 'time': 300},
                {'title': 'Deep Learning with Python Book', 'type': 'article', 'url': 'https://www.manning.com/books/deep-learning-with-python', 'content': 'Comprehensive deep learning guide', 'difficulty': 8, 'time': 600},
                {'title': 'TensorFlow Playground', 'type': 'interactive', 'url': 'https://playground.tensorflow.org/', 'content': 'Interactive neural network visualization', 'difficulty': 6, 'time': 30}
            ]
            for resource in dl_resources:
                Resource.objects.create(topic=deeplearning_topic, **resource)

    def add_cybersecurity_content(self):
        cybersecurity, _ = Subject.objects.get_or_create(name='Cybersecurity')
        
        # Ethical Hacking Basics
        ethical_hacking, created = Topic.objects.get_or_create(
            name='Ethical Hacking Fundamentals',
            subject=cybersecurity,
            defaults={'difficulty_level': 6, 'estimated_hours': 40}
        )
        
        if created:
            hacking_resources = [
                {'title': 'Ethical Hacking Full Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=3Kq1MIfTWCE', 'content': 'Complete ethical hacking course', 'difficulty': 6, 'time': 600},
                {'title': 'Kali Linux Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=lZAoFs75_cs', 'content': 'Penetration testing with Kali Linux', 'difficulty': 7, 'time': 120},
                {'title': 'OWASP Top 10 Guide', 'type': 'article', 'url': 'https://owasp.org/www-project-top-ten/', 'content': 'Top 10 web application security risks', 'difficulty': 6, 'time': 90},
                {'title': 'Cybersecurity Career Guide', 'type': 'article', 'url': 'https://www.sans.org/cybersecurity-careers/', 'content': 'SANS cybersecurity career roadmap', 'difficulty': 5, 'time': 60},
                {'title': 'HackTheBox Academy', 'type': 'interactive', 'url': 'https://academy.hackthebox.com/', 'content': 'Hands-on penetration testing labs', 'difficulty': 7, 'time': 720},
                {'title': 'OverTheWire Wargames', 'type': 'interactive', 'url': 'https://overthewire.org/wargames/', 'content': 'Security challenges and wargames', 'difficulty': 6, 'time': 480}
            ]
            for resource in hacking_resources:
                Resource.objects.create(topic=ethical_hacking, **resource)

        # Network Security
        network_security, created = Topic.objects.get_or_create(
            name='Network Security Fundamentals',
            subject=cybersecurity,
            defaults={'difficulty_level': 7, 'estimated_hours': 35}
        )
        
        if created:
            network_resources = [
                {'title': 'Network Security Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=hxSqVASLy5Y', 'content': 'Complete network security fundamentals', 'difficulty': 7, 'time': 480},
                {'title': 'Wireshark Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=TkCSr30UojM', 'content': 'Network analysis with Wireshark', 'difficulty': 6, 'time': 60},
                {'title': 'Cisco Networking Academy', 'type': 'interactive', 'url': 'https://www.netacad.com/courses/cybersecurity', 'content': 'Cisco cybersecurity courses', 'difficulty': 7, 'time': 600},
                {'title': 'Nmap Network Discovery', 'type': 'article', 'url': 'https://nmap.org/book/', 'content': 'Network discovery and security auditing', 'difficulty': 7, 'time': 240}
            ]
            for resource in network_resources:
                Resource.objects.create(topic=network_security, **resource)

    def add_game_development_content(self):
        game_dev, _ = Subject.objects.get_or_create(name='Game Development')
        
        # Unity Game Development
        unity_topic, created = Topic.objects.get_or_create(
            name='Unity Game Development',
            subject=game_dev,
            defaults={'difficulty_level': 6, 'estimated_hours': 50}
        )
        
        if created:
            unity_resources = [
                {'title': 'Unity Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=gB1F9G0JXOo', 'content': 'Complete Unity game development course', 'difficulty': 6, 'time': 600},
                {'title': 'Unity 2D Game Development', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=nPW6tKeapsM', 'content': 'Create 2D games in Unity', 'difficulty': 5, 'time': 240},
                {'title': 'Unity Official Learn Platform', 'type': 'interactive', 'url': 'https://learn.unity.com/', 'content': 'Official Unity learning resources', 'difficulty': 5, 'time': 480},
                {'title': 'Unity Documentation', 'type': 'article', 'url': 'https://docs.unity3d.com/Manual/', 'content': 'Comprehensive Unity manual', 'difficulty': 6, 'time': 300},
                {'title': 'Unity Asset Store', 'type': 'article', 'url': 'https://assetstore.unity.com/', 'content': 'Game assets and tools for Unity', 'difficulty': 4, 'time': 60}
            ]
            for resource in unity_resources:
                Resource.objects.create(topic=unity_topic, **resource)

        # Game Design Principles
        game_design, created = Topic.objects.get_or_create(
            name='Game Design Principles',
            subject=game_dev,
            defaults={'difficulty_level': 4, 'estimated_hours': 25}
        )
        
        if created:
            design_resources = [
                {'title': 'Game Design Theory and Practice', 'type': 'article', 'url': 'https://www.gamasutra.com/view/feature/131494/the_art_of_game_design_a_book_of_.php', 'content': 'Fundamental game design principles', 'difficulty': 5, 'time': 480},
                {'title': 'Level Design Workshop', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=09r1B9cVEQY', 'content': 'Level design fundamentals and techniques', 'difficulty': 5, 'time': 90},
                {'title': 'Game Mechanics Design', 'type': 'interactive', 'url': 'https://www.coursera.org/learn/game-development', 'content': 'Game mechanics and systems design', 'difficulty': 5, 'time': 360}
            ]
            for resource in design_resources:
                Resource.objects.create(topic=game_design, **resource)

    def add_database_content(self):
        database, _ = Subject.objects.get_or_create(name='Database Systems')
        
        # SQL Fundamentals
        sql_topic, created = Topic.objects.get_or_create(
            name='SQL Database Fundamentals',
            subject=database,
            defaults={'difficulty_level': 4, 'estimated_hours': 30}
        )
        
        if created:
            sql_resources = [
                {'title': 'SQL Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=HXV3zeQKqGY', 'content': 'Complete SQL database course', 'difficulty': 4, 'time': 240},
                {'title': 'PostgreSQL Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=qw--VYLpxG4', 'content': 'PostgreSQL database administration', 'difficulty': 5, 'time': 240},
                {'title': 'SQL Practice Problems', 'type': 'interactive', 'url': 'https://www.hackerrank.com/domains/sql', 'content': 'SQL coding challenges and practice', 'difficulty': 5, 'time': 300},
                {'title': 'W3Schools SQL Tutorial', 'type': 'article', 'url': 'https://www.w3schools.com/sql/', 'content': 'Interactive SQL tutorial and reference', 'difficulty': 3, 'time': 120},
                {'title': 'SQLBolt Interactive Lessons', 'type': 'interactive', 'url': 'https://sqlbolt.com/', 'content': 'Learn SQL with interactive exercises', 'difficulty': 4, 'time': 180}
            ]
            for resource in sql_resources:
                Resource.objects.create(topic=sql_topic, **resource)

        # NoSQL Databases
        nosql_topic, created = Topic.objects.get_or_create(
            name='NoSQL Database Systems',
            subject=database,
            defaults={'difficulty_level': 6, 'estimated_hours': 25}
        )
        
        if created:
            nosql_resources = [
                {'title': 'MongoDB Complete Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=ExcRbA7fy_A', 'content': 'Complete MongoDB NoSQL database course', 'difficulty': 6, 'time': 300},
                {'title': 'MongoDB Official Documentation', 'type': 'article', 'url': 'https://docs.mongodb.com/', 'content': 'Comprehensive MongoDB documentation', 'difficulty': 6, 'time': 240},
                {'title': 'MongoDB University', 'type': 'interactive', 'url': 'https://university.mongodb.com/', 'content': 'Official MongoDB courses and certification', 'difficulty': 6, 'time': 480}
            ]
            for resource in nosql_resources:
                Resource.objects.create(topic=nosql_topic, **resource)

    def add_ai_content(self):
        ai, _ = Subject.objects.get_or_create(name='Artificial Intelligence')
        
        # Natural Language Processing
        nlp_topic, created = Topic.objects.get_or_create(
            name='Natural Language Processing',
            subject=ai,
            defaults={'difficulty_level': 7, 'estimated_hours': 45}
        )
        
        if created:
            nlp_resources = [
                {'title': 'NLP with Python Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=X2vAabgKiuM', 'content': 'Complete natural language processing course', 'difficulty': 7, 'time': 360},
                {'title': 'spaCy NLP Library Tutorial', 'type': 'article', 'url': 'https://spacy.io/usage/spacy-101', 'content': 'Industrial-strength NLP with spaCy', 'difficulty': 6, 'time': 120},
                {'title': 'Hugging Face Transformers', 'type': 'interactive', 'url': 'https://huggingface.co/course/', 'content': 'State-of-the-art NLP models and tools', 'difficulty': 8, 'time': 480},
                {'title': 'NLTK Natural Language Toolkit', 'type': 'article', 'url': 'https://www.nltk.org/book/', 'content': 'Natural Language Processing with Python', 'difficulty': 7, 'time': 600}
            ]
            for resource in nlp_resources:
                Resource.objects.create(topic=nlp_topic, **resource)

        # Computer Vision
        cv_topic, created = Topic.objects.get_or_create(
            name='Computer Vision with OpenCV',
            subject=ai,
            defaults={'difficulty_level': 7, 'estimated_hours': 40}
        )
        
        if created:
            cv_resources = [
                {'title': 'OpenCV Computer Vision Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=oXlwWbU8l2o', 'content': 'Complete OpenCV computer vision course', 'difficulty': 7, 'time': 480},
                {'title': 'OpenCV Documentation', 'type': 'article', 'url': 'https://docs.opencv.org/4.x/', 'content': 'Official OpenCV documentation and tutorials', 'difficulty': 7, 'time': 300},
                {'title': 'PyImageSearch Tutorials', 'type': 'article', 'url': 'https://pyimagesearch.com/', 'content': 'Practical computer vision tutorials', 'difficulty': 6, 'time': 240}
            ]
            for resource in cv_resources:
                Resource.objects.create(topic=cv_topic, **resource)

    def add_ui_ux_content(self):
        design, _ = Subject.objects.get_or_create(name='UI/UX Design')
        
        # UI Design Fundamentals
        ui_design, created = Topic.objects.get_or_create(
            name='UI Design Fundamentals',
            subject=design,
            defaults={'difficulty_level': 4, 'estimated_hours': 30}
        )
        
        if created:
            ui_resources = [
                {'title': 'UI Design Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=c9Wg6Cb_YlU', 'content': 'Complete UI design fundamentals', 'difficulty': 4, 'time': 300},
                {'title': 'Figma UI Design Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=FTlczfBm7JY', 'content': 'UI design with Figma', 'difficulty': 4, 'time': 180},
                {'title': 'Figma Interactive Tutorial', 'type': 'interactive', 'url': 'https://www.figma.com/resources/learn-design/', 'content': 'Official Figma design courses', 'difficulty': 4, 'time': 240},
                {'title': 'Material Design Guidelines', 'type': 'article', 'url': 'https://material.io/design/', 'content': 'Google Material Design principles', 'difficulty': 4, 'time': 120}
            ]
            for resource in ui_resources:
                Resource.objects.create(topic=ui_design, **resource)

        # UX Research & Testing
        ux_research, created = Topic.objects.get_or_create(
            name='UX Research & User Testing',
            subject=design,
            defaults={'difficulty_level': 5, 'estimated_hours': 25}
        )
        
        if created:
            ux_resources = [
                {'title': 'UX Research Methods', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=Ovj4hFxko7c', 'content': 'User experience research methodology', 'difficulty': 5, 'time': 120},
                {'title': 'Nielsen Norman Group Articles', 'type': 'article', 'url': 'https://www.nngroup.com/articles/', 'content': 'UX research and usability articles', 'difficulty': 5, 'time': 300},
                {'title': 'Google UX Design Course', 'type': 'interactive', 'url': 'https://www.coursera.org/professional-certificates/google-ux-design', 'content': 'Professional UX design certificate', 'difficulty': 5, 'time': 1200}
            ]
            for resource in ux_resources:
                Resource.objects.create(topic=ux_research, **resource)

    def add_blockchain_content(self):
        blockchain, _ = Subject.objects.get_or_create(name='Blockchain Technology')
        
        # Blockchain Fundamentals
        blockchain_basics, created = Topic.objects.get_or_create(
            name='Blockchain Fundamentals',
            subject=blockchain,
            defaults={'difficulty_level': 6, 'estimated_hours': 35}
        )
        
        if created:
            blockchain_resources = [
                {'title': 'Blockchain Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=gyMwXuJrbJQ', 'content': 'Complete blockchain technology course', 'difficulty': 6, 'time': 360},
                {'title': 'Ethereum Smart Contracts', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=M576WGiDBdQ', 'content': 'Ethereum and smart contract development', 'difficulty': 7, 'time': 240},
                {'title': 'Solidity Documentation', 'type': 'article', 'url': 'https://docs.soliditylang.org/', 'content': 'Solidity smart contract programming', 'difficulty': 7, 'time': 180},
                {'title': 'CryptoZombies', 'type': 'interactive', 'url': 'https://cryptozombies.io/', 'content': 'Learn blockchain programming through games', 'difficulty': 6, 'time': 300}
            ]
            for resource in blockchain_resources:
                Resource.objects.create(topic=blockchain_basics, **resource)

    def add_advanced_topics(self):
        # Add more advanced topics to existing subjects
        web_dev = Subject.objects.get(name='Web Development')
        
        # GraphQL API Development
        graphql_topic, created = Topic.objects.get_or_create(
            name='GraphQL API Development',
            subject=web_dev,
            defaults={'difficulty_level': 7, 'estimated_hours': 20}
        )
        
        if created:
            graphql_resources = [
                {'title': 'GraphQL Complete Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=ed8SzALpx1Q', 'content': 'Complete GraphQL API development', 'difficulty': 7, 'time': 240},
                {'title': 'GraphQL Official Documentation', 'type': 'article', 'url': 'https://graphql.org/learn/', 'content': 'Learn GraphQL query language', 'difficulty': 6, 'time': 120},
                {'title': 'Apollo GraphQL Platform', 'type': 'interactive', 'url': 'https://www.apollographql.com/tutorials/', 'content': 'Apollo GraphQL tutorials and tools', 'difficulty': 7, 'time': 300}
            ]
            for resource in graphql_resources:
                Resource.objects.create(topic=graphql_topic, **resource)

        # Progressive Web Apps
        pwa_topic, created = Topic.objects.get_or_create(
            name='Progressive Web Applications',
            subject=web_dev,
            defaults={'difficulty_level': 6, 'estimated_hours': 25}
        )
        
        if created:
            pwa_resources = [
                {'title': 'PWA Complete Guide', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=sFsRylCQblw', 'content': 'Progressive Web App development', 'difficulty': 6, 'time': 180},
                {'title': 'Google PWA Guidelines', 'type': 'article', 'url': 'https://web.dev/progressive-web-apps/', 'content': 'Google progressive web app guidelines', 'difficulty': 6, 'time': 90},
                {'title': 'PWA Builder by Microsoft', 'type': 'interactive', 'url': 'https://www.pwabuilder.com/', 'content': 'Build PWAs with Microsoft tools', 'difficulty': 5, 'time': 60}
            ]
            for resource in pwa_resources:
                Resource.objects.create(topic=pwa_topic, **resource)

        # Add more topics to existing subjects
        data_science = Subject.objects.get(name='Data Science')
        
        # Big Data Analytics
        bigdata_topic, created = Topic.objects.get_or_create(
            name='Big Data Analytics with Apache Spark',
            subject=data_science,
            defaults={'difficulty_level': 8, 'estimated_hours': 50}
        )
        
        if created:
            bigdata_resources = [
                {'title': 'Apache Spark Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=_C8kWso4ne4', 'content': 'Big data processing with Apache Spark', 'difficulty': 8, 'time': 360},
                {'title': 'PySpark Tutorial', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=_C8kWso4ne4', 'content': 'Spark with Python for data analysis', 'difficulty': 7, 'time': 240},
                {'title': 'Apache Spark Documentation', 'type': 'article', 'url': 'https://spark.apache.org/docs/latest/', 'content': 'Official Apache Spark documentation', 'difficulty': 8, 'time': 300},
                {'title': 'Databricks Community Edition', 'type': 'interactive', 'url': 'https://community.cloud.databricks.com/', 'content': 'Free Spark cloud environment', 'difficulty': 7, 'time': 480}
            ]
            for resource in bigdata_resources:
                Resource.objects.create(topic=bigdata_topic, **resource)

        # Time Series Analysis
        timeseries_topic, created = Topic.objects.get_or_create(
            name='Time Series Analysis & Forecasting',
            subject=data_science,
            defaults={'difficulty_level': 7, 'estimated_hours': 35}
        )
        
        if created:
            ts_resources = [
                {'title': 'Time Series Forecasting Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=d4Sn6ny_5LI', 'content': 'Complete time series analysis course', 'difficulty': 7, 'time': 300},
                {'title': 'Prophet Time Series Forecasting', 'type': 'article', 'url': 'https://facebook.github.io/prophet/', 'content': 'Facebook Prophet forecasting tool', 'difficulty': 6, 'time': 120},
                {'title': 'Time Series with Python', 'type': 'interactive', 'url': 'https://www.kaggle.com/learn/time-series', 'content': 'Kaggle time series course', 'difficulty': 7, 'time': 300}
            ]
            for resource in ts_resources:
                Resource.objects.create(topic=timeseries_topic, **resource)

        # Add Cloud Computing topics
        devops = Subject.objects.get(name='DevOps & Cloud')
        
        # Kubernetes Orchestration
        k8s_topic, created = Topic.objects.get_or_create(
            name='Kubernetes Container Orchestration',
            subject=devops,
            defaults={'difficulty_level': 8, 'estimated_hours': 45}
        )
        
        if created:
            k8s_resources = [
                {'title': 'Kubernetes Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=X48VuDVv0do', 'content': 'Complete Kubernetes orchestration course', 'difficulty': 8, 'time': 240},
                {'title': 'Kubernetes Official Documentation', 'type': 'article', 'url': 'https://kubernetes.io/docs/', 'content': 'Comprehensive Kubernetes documentation', 'difficulty': 8, 'time': 360},
                {'title': 'Kubernetes Interactive Tutorials', 'type': 'interactive', 'url': 'https://kubernetes.io/docs/tutorials/', 'content': 'Hands-on Kubernetes tutorials', 'difficulty': 7, 'time': 300},
                {'title': 'Play with Kubernetes', 'type': 'interactive', 'url': 'https://labs.play-with-k8s.com/', 'content': 'Try Kubernetes in browser', 'difficulty': 7, 'time': 120}
            ]
            for resource in k8s_resources:
                Resource.objects.create(topic=k8s_topic, **resource)

        # Terraform Infrastructure as Code
        terraform_topic, created = Topic.objects.get_or_create(
            name='Infrastructure as Code with Terraform',
            subject=devops,
            defaults={'difficulty_level': 7, 'estimated_hours': 30}
        )
        
        if created:
            terraform_resources = [
                {'title': 'Terraform Complete Course', 'type': 'video', 'url': 'https://www.youtube.com/watch?v=SLB_c_ayRMo', 'content': 'Complete Terraform infrastructure course', 'difficulty': 7, 'time': 240},
                {'title': 'Terraform Documentation', 'type': 'article', 'url': 'https://www.terraform.io/docs/', 'content': 'Official Terraform documentation', 'difficulty': 7, 'time': 180},
                {'title': 'HashiCorp Learn Terraform', 'type': 'interactive', 'url': 'https://learn.hashicorp.com/terraform', 'content': 'Interactive Terraform tutorials', 'difficulty': 7, 'time': 360}
            ]
            for resource in terraform_resources:
                Resource.objects.create(topic=terraform_topic, **resource)

        self.stdout.write('Enhanced learning content added successfully!')
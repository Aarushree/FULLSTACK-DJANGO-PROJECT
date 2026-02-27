import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ocms.settings')
django.setup()

from accounts.models import User
from courses.models import Category, Course

def run():
    # 1. Ensure we have an instructor
    instructor, created = User.objects.get_or_create(
        email='instructor@ocms.com',
        defaults={'full_name': 'Jane Instructor', 'role': 'INSTRUCTOR'}
    )
    if created:
        instructor.set_password('password123')
        instructor.save()

    # 2. Add categories
    web_dev, _ = Category.objects.get_or_create(name='Web Development', slug='web-development')
    data_sci, _ = Category.objects.get_or_create(name='Data Science', slug='data-science')
    design, _ = Category.objects.get_or_create(name='UI/UX Design', slug='ui-ux-design')

    # 3. Add courses
    courses = [
        {
            'title': 'The Complete Full-Stack Web Development Bootcamp',
            'description': 'Learn HTML, CSS, JavaScript, React, Node, and Django from scratch.',
            'price': 49.99,
            'level': 'Beginner',
            'category': web_dev,
        },
        {
            'title': 'Advanced Python for Data Science',
            'description': 'Master Pandas, NumPy, and Machine Learning algorithms.',
            'price': 59.99,
            'level': 'Advanced',
            'category': data_sci,
        },
        {
            'title': 'Mastering UI/UX Design with Figma',
            'description': 'A comprehensive guide to designing beautiful, user-centric interfaces.',
            'price': 29.99,
            'level': 'Intermediate',
            'category': design,
        },
        {
            'title': 'Django Rest Framework Essentials',
            'description': 'Build powerful, scalable REST APIs using Django.',
            'price': 39.99,
            'level': 'Intermediate',
            'category': web_dev,
        }
    ]

    for item in courses:
        Course.objects.get_or_create(
            title=item['title'],
            defaults={
                'description': item['description'],
                'price': item['price'],
                'level': item['level'],
                'instructor': instructor,
                'category': item['category'],
            }
        )

    print("Dummy courses and instructor added successfully!")

if __name__ == '__main__':
    run()

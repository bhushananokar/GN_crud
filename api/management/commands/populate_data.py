# api/management/commands/populate_data.py
from django.core.management.base import BaseCommand
from faker import Faker
import random
from api.models import SubscriptionPlan, Testimonial, Blog, BlogSection

class Command(BaseCommand):
    help = 'Populate database with fake data'

    def add_arguments(self, parser):
        parser.add_argument('--plans', type=int, default=5, help='Number of subscription plans to create')
        parser.add_argument('--testimonials', type=int, default=15, help='Number of testimonials to create')
        parser.add_argument('--blogs', type=int, default=10, help='Number of blogs to create')

    def handle(self, *args, **options):
        fake = Faker()
        
        # Clear existing data
        self.stdout.write('Clearing existing data...')
        SubscriptionPlan.objects.all().delete()
        Testimonial.objects.all().delete()
        Blog.objects.all().delete()

        # Create Subscription Plans
        self.stdout.write('Creating subscription plans...')
        plan_names = ['Basic', 'Premium', 'Enterprise', 'Starter', 'Professional', 'Ultimate']
        
        for i in range(options['plans']):
            plan = SubscriptionPlan.objects.create(
                plan_name=f"{random.choice(plan_names)} {fake.word().title()} Plan",
                features=[
                    fake.catch_phrase(),
                    fake.bs(),
                    f"24/7 {fake.word()} Support",
                    f"Advanced {fake.word().title()}",
                    f"{fake.word().title()} Analytics"
                ][:random.randint(3, 5)],
                base_monthly_price=round(random.uniform(9.99, 99.99), 2),
                base_annual_price=round(random.uniform(99.99, 999.99), 2),
                discount_percent=random.choice([None, random.randint(10, 30)])
            )
            self.stdout.write(f'  Created plan: {plan.plan_name}')

        # Create Testimonials
        self.stdout.write('Creating testimonials...')
        for i in range(options['testimonials']):
            testimonial = Testimonial.objects.create(
                type=random.choice(['COMPANY', 'PRODUCT']),
                person_name=fake.name(),
                person_image=fake.image_url(width=300, height=300),
                star_rating=random.randint(3, 5),  # Keep ratings positive
                description=fake.paragraph(nb_sentences=3),
                person_designation=fake.job()
            )
            self.stdout.write(f'  Created testimonial: {testimonial.person_name}')

        # Create Blogs
        self.stdout.write('Creating blogs...')
        blog_topics = [
            'company culture', 'product development', 'industry trends',
            'customer success', 'technology insights', 'business strategy',
            'innovation', 'team building', 'market analysis', 'future vision'
        ]
        
        for i in range(options['blogs']):
            blog = Blog.objects.create(
                type=random.choice(['COMPANY', 'PRODUCT']),
                title=fake.sentence(nb_words=6)[:-1],  # Remove the period
                description=fake.paragraph(nb_sentences=2),
                hero_image=fake.image_url(width=800, height=400),
                tags=[
                    fake.random_element(blog_topics) for _ in range(random.randint(2, 4))
                ],
                meta_title=fake.sentence(nb_words=8)[:-1],
                meta_description=fake.paragraph(nb_sentences=1)
            )
            
            # Create blog sections
            num_sections = random.randint(2, 5)
            for j in range(num_sections):
                BlogSection.objects.create(
                    blog=blog,
                    heading=fake.sentence(nb_words=4)[:-1],
                    description=f"<p>{fake.paragraph(nb_sentences=4)}</p><p>{fake.paragraph(nb_sentences=3)}</p>",
                    images=[
                        fake.image_url(width=600, height=300) for _ in range(random.randint(1, 3))
                    ],
                    order=j + 1
                )
            
            self.stdout.write(f'  Created blog: {blog.title} with {num_sections} sections')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated database with:\n'
                f'  - {options["plans"]} subscription plans\n'
                f'  - {options["testimonials"]} testimonials\n'
                f'  - {options["blogs"]} blogs'
            )
        )
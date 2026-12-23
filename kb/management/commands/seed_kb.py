from django.core.management.base import BaseCommand

from kb.models import KBEntry

C = KBEntry.Category

ENTRIES = [
    (
        "What is select_related in Django ORM?",
        "select_related performs a SQL JOIN and fetches the related object in the same query. "
        "Use it for ForeignKey and OneToOne relations to avoid the N+1 query problem.",
        C.DATABASE,
    ),
    (
        "What is the difference between select_related and prefetch_related?",
        "select_related uses a JOIN and works for single-valued relations. prefetch_related runs a "
        "separate query per relation and joins the results in Python, so it also works for "
        "ManyToMany and reverse ForeignKey relations.",
        C.DATABASE,
    ),
    (
        "How does transaction.atomic() work?",
        "transaction.atomic() opens a database transaction. If the block finishes, the changes are "
        "committed; if an exception is raised, everything inside the block is rolled back.",
        C.DATABASE,
    ),
    (
        "When should I use database indexes?",
        "Add an index on columns you filter, join or sort on often. Indexes speed up reads but slow "
        "down writes a little and take extra disk space.",
        C.DATABASE,
    ),
    (
        "What is a JWT token?",
        "A JSON Web Token is a signed string with three parts: header, payload and signature. The "
        "server can verify the signature without storing sessions, which makes it handy for "
        "stateless API authentication.",
        C.API,
    ),
    (
        "How do I send a JWT token with an API request?",
        "Put it in the Authorization header using the Bearer scheme: Authorization: Bearer <token>. "
        "The server reads the header, checks the signature and expiry, and identifies the user.",
        C.API,
    ),
    (
        "What HTTP status code should an API return for an unauthenticated request?",
        "Return 401 Unauthorized when no valid credentials were sent. Use 403 Forbidden when the "
        "user is authenticated but is not allowed to access the resource.",
        C.API,
    ),
    (
        "What is rate limiting in an API?",
        "Rate limiting caps how many requests a client can make in a time window. It protects the "
        "API from abuse and keeps usage fair between customers.",
        C.API,
    ),
    (
        "When should I use Q objects in Django?",
        "Use Q objects when you need OR conditions or negation in a filter, for example "
        "Q(question__icontains=term) | Q(answer__icontains=term).",
        C.FRAMEWORK,
    ),
    (
        "What are Django signals?",
        "Signals let decoupled code react to events such as post_save or pre_delete. A common use "
        "is creating a profile row automatically when a new User is saved.",
        C.FRAMEWORK,
    ),
    (
        "What is Django REST Framework used for?",
        "Django REST Framework adds serializers, class-based API views, authentication and "
        "permission classes on top of Django, which makes building JSON APIs much faster.",
        C.FRAMEWORK,
    ),
    (
        "What is the difference between horizontal and vertical scaling?",
        "Vertical scaling means giving one server more CPU or memory. Horizontal scaling means "
        "adding more servers behind a load balancer. Cloud platforms make horizontal scaling easy.",
        C.CLOUD,
    ),
    (
        "Why run PostgreSQL in Docker during development?",
        "Docker gives every developer the same database version with one command, keeps the host "
        "machine clean, and the data lives in a volume you can wipe at any time.",
        C.CLOUD,
    ),
    (
        "What is an environment variable and why store secrets in .env?",
        "Environment variables hold configuration outside the code. Keeping database passwords and "
        "secret keys in a .env file that is not committed stops them from leaking through git.",
        C.GENERAL,
    ),
]


class Command(BaseCommand):
    help = "Load sample Q&A entries into the knowledge base"

    def handle(self, *args, **options):
        created = 0
        for question, answer, category in ENTRIES:
            _, is_new = KBEntry.objects.get_or_create(
                question=question,
                defaults={"answer": answer, "category": category},
            )
            created += is_new

        self.stdout.write(
            self.style.SUCCESS(f"Added {created} entries ({KBEntry.objects.count()} total).")
        )

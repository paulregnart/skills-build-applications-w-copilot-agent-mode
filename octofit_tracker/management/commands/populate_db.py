from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, Workout, Leaderboard

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        # Delete existing data
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Workout.objects.all().delete()
        Leaderboard.objects.all().delete()

        # Create teams
        marvel = Team.objects.create(name='Team Marvel', universe='Marvel')
        dc = Team.objects.create(name='Team DC', universe='DC')

        # Create users
        ironman = User.objects.create(email='ironman@marvel.com', username='Iron Man', team=marvel)
        captain = User.objects.create(email='captain@marvel.com', username='Captain America', team=marvel)
        batman = User.objects.create(email='batman@dc.com', username='Batman', team=dc)
        superman = User.objects.create(email='superman@dc.com', username='Superman', team=dc)

        # Create activities
        Activity.objects.create(user=ironman, type='Running', duration=30, date='2026-02-08')
        Activity.objects.create(user=captain, type='Cycling', duration=45, date='2026-02-08')
        Activity.objects.create(user=batman, type='Swimming', duration=25, date='2026-02-08')
        Activity.objects.create(user=superman, type='Flying', duration=60, date='2026-02-08')

        # Create workouts
        w1 = Workout.objects.create(name='Super Strength', description='Strength workout for heroes')
        w2 = Workout.objects.create(name='Agility Training', description='Agility workout for heroes')
        w1.suggested_for.add(marvel, dc)
        w2.suggested_for.add(marvel)

        # Create leaderboard
        Leaderboard.objects.create(team=marvel, points=150)
        Leaderboard.objects.create(team=dc, points=120)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data'))

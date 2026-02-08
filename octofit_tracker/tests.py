from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class ModelTests(TestCase):
    def setUp(self):
        marvel = Team.objects.create(name='Team Marvel', universe='Marvel')
        dc = Team.objects.create(name='Team DC', universe='DC')
        user1 = User.objects.create(email='ironman@marvel.com', username='Iron Man', team=marvel)
        user2 = User.objects.create(email='batman@dc.com', username='Batman', team=dc)
        Activity.objects.create(user=user1, type='Running', duration=30, date='2026-02-08')
        Workout.objects.create(name='Super Strength', description='Strength workout for heroes')
        Leaderboard.objects.create(team=marvel, points=100)

    def test_user_team(self):
        user = User.objects.get(username='Iron Man')
        self.assertEqual(user.team.name, 'Team Marvel')

    def test_leaderboard_points(self):
        marvel = Team.objects.get(name='Team Marvel')
        leaderboard = Leaderboard.objects.get(team=marvel)
        self.assertEqual(leaderboard.points, 100)

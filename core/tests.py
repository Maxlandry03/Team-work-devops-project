from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class HomePageTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'FindIt & NeedIt')


class AuthTests(TestCase):
    password = 'Str0ng-Passw0rd!'

    def register_data(self, **overrides):
        return {
            'username': 'alice',
            'email': 'alice@example.com',
            'password1': self.password,
            'password2': self.password,
            'phone': '+237600000000',
            'town': 'Douala',
            **overrides,
        }

    def test_register_page_loads(self):
        self.assertEqual(self.client.get('/register/').status_code, 200)

    def test_register_creates_user_and_profile_and_logs_in(self):
        response = self.client.post('/register/', self.register_data())
        self.assertRedirects(response, reverse('home'))
        user = User.objects.get(username='alice')
        self.assertEqual(user.email, 'alice@example.com')
        self.assertTrue(user.check_password(self.password))
        self.assertEqual(user.profile.phone, '+237600000000')
        self.assertEqual(user.profile.town, 'Douala')
        self.assertEqual(self.client.session['_auth_user_id'], str(user.pk))

    def test_invalid_registration_creates_nothing(self):
        response = self.client.post('/register/', self.register_data(password2='different'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('password2', response.context['form'].errors)
        self.assertFalse(User.objects.exists())

    def test_profile_created_automatically(self):
        user = User.objects.create_user('bob', password=self.password)
        self.assertEqual(user.profile.town, '')

    def test_login_page_loads(self):
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'registration/login.html')

    def test_login_redirects_home(self):
        User.objects.create_user('bob', password=self.password)
        response = self.client.post('/login/', {'username': 'bob', 'password': self.password})
        self.assertRedirects(response, reverse('home'))

    def test_logout_via_post(self):
        self.client.force_login(User.objects.create_user('bob'))
        response = self.client.post('/logout/')
        self.assertRedirects(response, reverse('home'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_profile_redirects_when_anonymous(self):
        self.assertRedirects(self.client.get('/profile/'), '/login/?next=/profile/')

    def test_profile_shows_and_updates_data(self):
        user = User.objects.create_user('bob')
        self.client.force_login(user)
        user.profile.town = 'Yaounde'
        user.profile.save()
        self.assertContains(self.client.get('/profile/'), 'Yaounde')
        response = self.client.post('/profile/', {'phone': '699', 'town': 'Buea'})
        self.assertRedirects(response, '/profile/')
        user.profile.refresh_from_db()
        self.assertEqual((user.profile.phone, user.profile.town), ('699', 'Buea'))

    def test_profile_page_recreates_missing_profile(self):
        user = User.objects.create_user('legacy')
        user.profile.delete()
        self.client.force_login(User.objects.get(pk=user.pk))
        self.assertEqual(self.client.get('/profile/').status_code, 200)

    def test_navbar_links(self):
        response = self.client.get('/')
        self.assertContains(response, 'href="/login/"')
        self.assertContains(response, 'href="/register/"')
        self.client.force_login(User.objects.create_user('bob'))
        response = self.client.get('/')
        self.assertContains(response, 'bob')
        self.assertContains(response, 'href="/profile/"')
        self.assertContains(response, 'action="/logout/"')
        self.assertNotContains(response, 'href="/login/"')

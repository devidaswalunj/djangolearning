import io
import tempfile
from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from Hospitalstaffprojectapp.models import Doctor


def make_test_image(name='test.png'):
    """Return an in-memory PNG upload for testing ImageField submissions."""
    buf = io.BytesIO()
    Image.new('RGB', (10, 10), color='blue').save(buf, format='PNG')
    buf.seek(0)
    return SimpleUploadedFile(name, buf.read(), content_type='image/png')


class DoctorUploadTests(TestCase):
    def test_insertdoctor_with_photo_creates_media_file_and_renders(self):
        with tempfile.TemporaryDirectory() as tmp_media:
            with override_settings(MEDIA_ROOT=tmp_media):
                resp = self.client.post(
                    reverse('insertdoctor'),
                    {
                        'docid': '',
                        'fname': 'Asha',
                        'mname': '',
                        'lname': 'Patel',
                        'gender': 'Female',
                        'dob': '',
                        'email': 'asha@example.com',
                        'phone': '9876543210',
                        'reg_no': 'REG100',
                        'yoe': '',
                        'consultation_fee': '',
                        'bio': '',
                        'photo': make_test_image('asha.png'),
                    },
                )
                self.assertRedirects(resp, reverse('allstaff'))
                doc = Doctor.objects.get(email='asha@example.com')
                self.assertTrue(doc.doctor_photo.name.startswith('doctors/asha'))
                self.assertTrue(doc.doctor_photo.storage.exists(doc.doctor_photo.name))

                list_resp = self.client.get(reverse('allstaff'))
                self.assertContains(list_resp, doc.doctor_photo.url)
                self.assertTrue(doc.doctor_photo.url.startswith('/media/doctors/'))

    def test_insertdoctor_without_photo_succeeds(self):
        resp = self.client.post(
            reverse('insertdoctor'),
            {
                'docid': '',
                'fname': 'Ravi',
                'mname': '',
                'lname': 'Kumar',
                'gender': '',
                'dob': '',
                'email': 'ravi@example.com',
                'phone': '9876543211',
                'reg_no': 'REG101',
                'yoe': '',
                'consultation_fee': '',
                'bio': '',
            },
        )
        self.assertRedirects(resp, reverse('allstaff'))
        doc = Doctor.objects.get(email='ravi@example.com')
        self.assertFalse(bool(doc.doctor_photo))


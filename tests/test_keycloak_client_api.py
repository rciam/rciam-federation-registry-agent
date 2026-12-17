#!/usr/bin/env python3

import unittest
from unittest.mock import MagicMock

from Keycloak.KeycloakClientApi import KeycloakClientApi, _sanitize_service_account_first_name


class TestServiceAccountFirstName(unittest.TestCase):
    def test_replaces_every_forbidden_character(self):
        forbidden_characters = '0123456789.,;:!?@#$%^&*_+=~`()[]{}<>/\\|"'

        for character in forbidden_characters:
            with self.subTest(character=repr(character)):
                self.assertEqual(_sanitize_service_account_first_name("Alpha" + character + "Beta"), "Alpha Beta")

    def test_replaces_control_and_non_standard_whitespace(self):
        separators = ["\t", "\n", "\r", "\u00a0", "\u200b", "\u2028", "\u007f"]

        for separator in separators:
            with self.subTest(separator=repr(separator)):
                self.assertEqual(_sanitize_service_account_first_name("Alpha" + separator + "Beta"), "Alpha Beta")

    def test_collapses_whitespace_in_mixed_name(self):
        self.assertEqual(_sanitize_service_account_first_name("  Lab_42.API  "), "Lab API")

    def test_uses_fallback_when_no_usable_name_remains(self):
        self.assertEqual(_sanitize_service_account_first_name("123_@#\t"), "Service Account")

    def test_preserves_allowed_person_name_characters(self):
        self.assertEqual(
            _sanitize_service_account_first_name("Élodie O'Connor-Smith"),
            "Élodie O'Connor-Smith",
        )

    def test_update_user_sends_sanitized_first_name(self):
        client = KeycloakClientApi("https://keycloak.example", "example", "token")
        client.http_request = MagicMock()
        profile = {
            "id": "service-account-id",
            "email": "owner@example.org",
            "firstName": "Old Name",
            "attributes": {"voPersonID": ["service-account-id@example.org"]},
        }
        client_config = {
            "name": "Lab_42.API",
            "attributes": {"contacts": "owner@example.org"},
        }
        service_account_config = {
            "attribute_name": "voPersonID",
            "candidate": "id",
            "scope": "example.org",
        }

        client.update_user(profile, client_config, service_account_config)

        self.assertEqual(profile["firstName"], "Lab API")
        client.http_request.assert_called_once_with(
            "PUT",
            "https://keycloak.example/admin/realms/example/users/service-account-id",
            {"Authorization": "Bearer token"},
            profile,
        )

    def test_update_user_skips_put_when_profile_is_already_sanitized(self):
        client = KeycloakClientApi("https://keycloak.example", "example", "token")
        client.http_request = MagicMock()
        profile = {
            "id": "service-account-id",
            "email": "owner@example.org",
            "firstName": "Lab API",
            "attributes": {"voPersonID": ["service-account-id@example.org"]},
        }
        client_config = {
            "name": "Lab_42.API",
            "attributes": {"contacts": "owner@example.org"},
        }
        service_account_config = {
            "attribute_name": "voPersonID",
            "candidate": "id",
            "scope": "example.org",
        }

        client.update_user(profile, client_config, service_account_config)

        client.http_request.assert_not_called()


if __name__ == "__main__":
    unittest.main()
